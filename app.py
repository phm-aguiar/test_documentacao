import streamlit as st
import sqlite3
import sqlite_vec
import struct
from ollama import Client

# 1. Configuração da Página Web
st.set_page_config(page_title="42 RAG - Cérebro Privado", page_icon="🧠", layout="centered")
st.title("🧠 Meu Cérebro Artificial (42 RAG)")
st.caption("Conectado localmente aos seus arquivos Markdown via Ollama + SQLite-vec")

# Inicializa cliente Ollama
cliente_ollama = Client(host='http://127.0.0.1:11434')
EMBEDDING_MODEL = 'nomic-embed-text'
CHAT_MODEL = 'qwen2.5-coder'

def vetor_para_blob(vetor):
    return struct.pack(f"<{len(vetor)}f", *vetor)

def buscar_contexto(pergunta):
    """Abre o banco, busca os vetores e fecha (evita o database locked)"""
    db = sqlite3.connect("banco_conhecimento.db")
    db.enable_load_extension(True)
    sqlite_vec.load(db)
    db.enable_load_extension(False)
    
    resposta_embed = cliente_ollama.embeddings(model=EMBEDDING_MODEL, prompt=pergunta)
    vetor_pergunta = resposta_embed['embedding']
    
    # Usando K=8 para trazer bastante contexto
    cursor = db.execute("""
        SELECT d.arquivo_origem, d.titulo, d.conteudo
        FROM vetores v
        JOIN documentos d ON v.id = d.id
        WHERE v.embedding MATCH ? AND k = 8
        ORDER BY v.distance
    """, (vetor_para_blob(vetor_pergunta),))
    
    resultados = cursor.fetchall()
    db.close()
    return resultados

# 2. Gerenciamento da Memória (Histórico do Chat)
if "mensagens" not in st.session_state:
    st.session_state.mensagens = []

# Desenha as mensagens antigas na tela
for msg in st.session_state.mensagens:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# 3. Caixa de texto para nova pergunta
if pergunta := st.chat_input("Pergunte algo sobre seus documentos..."):
    
    # Mostra a pergunta do usuário na tela
    with st.chat_message("user"):
        st.markdown(pergunta)
    st.session_state.mensagens.append({"role": "user", "content": pergunta})
    
    # 4. Busca o contexto e chama a IA
    with st.spinner("🕵️ Buscando nos seus arquivos..."):
        resultados = buscar_contexto(pergunta)
        
        contexto_formatado = ""
        fontes = set()
        for arquivo, titulo, conteudo in resultados:
            contexto_formatado += f"--- {arquivo} ---\n{conteudo}\n\n"
            fontes.add(arquivo)
        
        system_prompt = f"""Você é um assistente técnico especialista.
        Responda baseando-se EXCLUSIVAMENTE no contexto abaixo.
        
        CONTEXTO RECUPERADO:
        {contexto_formatado}"""
        
        # Prepara histórico limitando as últimas interações para não pesar
        mensagens_ia = [{'role': 'system', 'content': system_prompt}]
        mensagens_ia.extend(st.session_state.mensagens[-6:]) 
        
    # Mostra a resposta da IA
    with st.chat_message("assistant"):
        placeholder = st.empty()
        placeholder.markdown("🧠 Lendo contexto e pensando...")
        
        # Chama o Qwen2.5-coder
        resposta_ia = cliente_ollama.chat(model=CHAT_MODEL, messages=mensagens_ia)
        resposta_texto = resposta_ia['message']['content']
        
        # Formata o rodapé de fontes
        rodape_fontes = "\n\n---\n**📚 Fontes Consultadas:** " + ", ".join([f"`{f}`" for f in fontes])
        resposta_final = resposta_texto + rodape_fontes
        
        # Atualiza a tela com a resposta final
        placeholder.markdown(resposta_final)
        
    # Salva na memória da sessão
    st.session_state.mensagens.append({"role": "assistant", "content": resposta_final})