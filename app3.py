import openvino_genai as ov_genai
from time import perf_counter

# Aponta para a pasta que acabamos de criar
MODEL_DIR = "./qwen-int8-npu"
DEVICE = "NPU"

print(f"Carregando modelo {MODEL_DIR} na {DEVICE}... (isso pode demorar na primeira vez)")
inicio_load = perf_counter()

# Inicializa a NPU
pipe = ov_genai.LLMPipeline(MODEL_DIR, DEVICE, CACHE_DIR="./cache_npu")
fim_load = perf_counter()
print(f"Sucesso! Modelo carregado na NPU em {fim_load - inicio_load:.1f} segundos.\n")

# Vamos fazer uma pergunta para a NPU
pergunta = "Explique em um parágrafo curto o que é uma NPU (Neural Processing Unit) e por que ela é útil em um notebook."
print(f"Usuário: {pergunta}\n")

# Configurações simples de geração
config = ov_genai.GenerationConfig()
config.max_new_tokens = 200
config.temperature = 0.7

# Formato de prompt que o Qwen entende
prompt = f"<|im_start|>user\n{pergunta}<|im_end|>\n<|im_start|>assistant\n"

print("NPU (pensando...):")
inicio_gen = perf_counter()

# Gera a resposta
resposta = pipe.generate(prompt, config)

fim_gen = perf_counter()

print(f"{resposta}\n")
print(f"Tempo de geração: {fim_gen - inicio_gen:.1f} segundos.")