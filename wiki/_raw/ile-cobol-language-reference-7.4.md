---
resumo: "O conceito principal descreve o uso de cláusulas no COBOL para indicar bytes implícitos de preenchimento (FILLER) ou definição de tipos de dados, como BINARY, DISPLAY e ALPHANUMERIC."
---

#

```cobol

```cobol

```cobol
     Indicates implicit FILLER bytes allocated when the following data item is explicitly synchronized
```

```

```

*

```cobol

```cobol

```cobol
     The first byte of a BINARY item that has been synchronized
```

```

```

$

```cobol

```cobol

```cobol
     Indicates implicit FILLER bytes allocated when a non-elementary item is subject to an OCCURS clause
```

```

```

9

```cobol

```cobol

```cobol
     Indicates bytes allocated for a numeric DISPLAY character
```

```

```

X

```cobol

```cobol

```cobol
     Indicates bytes allocated for an alphanumeric DISPLAY character

         C
              Indicates bytes allocated for a BINARY data storage
```

```

```

> **IBM Extension**
TYPE Clause


```cobol

```cobol

```cobol
         The TYPE clause indicates that the data description of the subject of the entry is specified by a user-
         defined data type. The user-defined data type is defined using the TYPEDEF clause, which is described in
         "TYPEDEF Clause" on page 207.

                TYPE type-name-1

         The following general rules apply:

          If type-name-1 (defined using the TYPEDEF clause) describes a group item, then the subject of the
           TYPE clause is a group item whose subordinate elements have the same names, descriptions, and
           hierarchies as the subordinate elements of type-name-1.

           Note: Since the subject of the TYPE clause may have a level number as high as 49 and type-name-1
           may be a group item with 49 levels, the number of levels of this hierarchy may exceed 49. In fact, since
           descriptions of type-names may reference other type-names, there is no limit to the number of levels in
           this hierarchy.
          If a VALUE clause is specified in the data description of the subject of the TYPE clause, any VALUE
           clause specified in the description of type-name-1 is ignored for this entry.
          The scoping rules for type names are similar to the scoping rules for data names.
          Reference modification is not allowed for an elementary item that is the subject of a TYPE clause.
          The description of type-name-1, including its subordinate data items, cannot contain a LIKE clause that
           references the subject of the TYPE clause (referencing type-name-1), or any group item to which the
           subject of the TYPE clause is subordinate.
          The description of type-name-1, including its subordinate data items, cannot contain a TYPE clause
           that references the record to which the subject of the TYPE clause (that references type-name-1), is
           subordinate

           For example, A is a group item defined using the TYPEDEF clause. B is also a group item defined using
           the TYPEDEF clause, but which also includes a subordinate item of TYPE A. This being the case, the type
           definition for A cannot include items of TYPE B.
          The subject of a TYPE clause cannot be renamed in whole, or in part.
          The subject of a TYPE clause cannot be redefined explicitly or implicitly.
          If the subject of a TYPE clause is subordinate to a group item, the data description of the group item
           cannot contain the USAGE clause.
          The TYPE clause cannot occur in a data description entry with the BLANK WHEN ZERO, FORMAT,
           JUSTIFIED, LIKE, PICTURE, REDEFINES, RENAMES, SIGN, SYNCHRONIZED, or USAGE clause.
          The TYPE clause can be specified in a data description entry with the EXTERNAL, GLOBAL, OCCURS,
           TYPEDEF, and VALUE clauses.

         For more information about using the TYPE and TYPEDEF clauses, refer to the IBM Rational Development
         Studio for i: ILE COBOL Programmer's Guide.
```

```

```

> **End of IBM Extension**
USAGE Clause


```cobol

```cobol

```cobol
         The USAGE clause specifies the format in which data is represented in storage. The format may be
         restricted if certain Procedure Division statements are used.
```

```

```

USAGE Clause - Format                          BINARY


```cobol

```cobol

```cobol
           USAGE                        COMPUTATIONAL
                                IS
                                                 COMP
                                     COMPUTATIONAL-1 1

                                              COMP-1 1
                                     COMPUTATIONAL-2 1

                                              COMP-2 1
                                     COMPUTATIONAL-3 1

                                              COMP-3 1
                                     COMPUTATIONAL-4 1

                                              COMP-4 1
                                     COMPUTATIONAL-5 1

                                              COMP-5 1

                                               DISPLAY
                                            DISPLAY-1 1

                                                INDEX
                                            NATIONAL 1

                                        PACKED-DECIMAL
                                             POINTER 1

                                    PROCEDURE-POINTER 1
```

```

```

Notes:

```cobol

```cobol

```cobol
    1 IBM Extension
```

```

```

The following table outlines the phrase that is used for the various data items specified by the USAGE
clause.

Table 18. Usage Clause Data Items

Data Item                                       Phrase in USAGE Clause

Binary (computational item)                     BINARY or

```cobol

```cobol

```cobol
                                                COMPUTATIONAL-41 or
                                                COMP-41
```

```

```

Native binary (computational item)              COMPUTATIONAL-51 or

```cobol

```cobol

```cobol
                                                COMP-51
```

```

```

Packed-decimal/Internal decimal (computational  PACKED-DECIMAL or
item)

```cobol

```cobol

```cobol
                                                COMPUTATIONAL or

                                                COMP or
                                                COMPUTATIONAL-31 or
                                                COMP-31
```

```

```

Table 18. Usage Clause Data Items (continued)  Phrase in USAGE Clause
Data Item                                      COMPUTATIONAL-11 or
Internal floating point (computational item)   COMP-11 (4-byte)

```cobol

```cobol

```cobol
                                               COMPUTATIONAL-21 or
```

```

```

Numeric DISPLAY items                          COMP-21 (8-byte)
   External decimal (zoned decimal)            DISPLAY
   External floating-point1

```cobol

```cobol

```cobol
                                               DISPLAY
```

```

```

Non-numeric DISPLAY items
   Alphabetic                                  DISPLAY-1
   Alphanumeric
   Alphanumeric-edited                         NATIONAL
   Numeric-edited items
   Boolean1                                    INDEX
   Date time, and timestamp1                   POINTER

```cobol

```cobol

```cobol
                                               PROCEDURE-POINTER
```

```

```

DBCS1
DBCS-edited1

National1
National-edited1
National numeric1
National numeric-edited1

Index
Pointer1
Procedure-pointer1

Note:
1. IBM Extension

The USAGE clause can be specified for an entry at any level (other than 66 or 88). However, if it is
specified at the group level, it applies to each elementary item in the group rather than to the group itself.
The usage of an elementary item must not contradict the usage specified on the owning group item.

When the USAGE clause is not specified at either the group or elementary level, it is assumed that the
usage is DISPLAY.
> **IBM Extension**
The TYPE clause cannot be specified in the same data description entry as the USAGE clause.

Data description entries with a TYPE clause cannot be subordinate to a data description entry that
contains a USAGE clause. For example, the following is illegal:

  01 FLAGS USAGE DISPLAY.

```cobol

```cobol

```cobol
       05 F-STATUS TYPE CHAR.
       05 FLAG-ACTIVE TYPE CHAR.
```

```

```

> **End of IBM Extension**
The PICTURE of a computational item may contain only:
9


```cobol

```cobol

```cobol
     One or more numeric character positions
```

```

```

S


```cobol

```cobol

```cobol
     One operational sign
```

```

```

V


```cobol

```cobol

```cobol
     One implied decimal point
```

```

```

P


```cobol

```cobol

```cobol
     One or more decimal scaling positions.
```

```

```

> **IBM Extension**
Unlike other computational items, COMPUTATIONAL-1 and COMPUTATIONAL-2 items (internal floating-
point) cannot have PICTURE strings.
> **End of IBM Extension**
```cobol

```cobol

```cobol
      COMPUTATIONAL or COMP Phrase

         The COMPUTATIONAL or COMP phrase is specified for internal decimal items. Such an item appears in
         storage as 2 digits per byte, with the sign contained in the 4 rightmost bits of the rightmost byte. An
         internal decimal item can contain any of the digits 0 through 9 plus a sign. If the PICTURE of an internal
         decimal item does not contain an S, the sign position is occupied by a bit configuration that is interpreted
         as positive. Of all USAGEs, USAGE COMP is the most efficient in terms of operational performance.
         For the ILE COBOL compiler, the COMPUTATIONAL phrase is synonymous with
          USAGE COMP-4(Binary), if option COMPASBIN is specified
          Otherwise, PACKED-DECIMAL.
```

```

```

> **IBM Extension**

```cobol

```cobol

```cobol
      COMPUTATIONAL-1 or COMP-1 Phrase

         The COMPUTATIONAL-1 or COMP-1 phrase is specified for internal floating-point items (single precision).
         COMP-1 items are 4 bytes long. The sign is contained in the first bit of the leftmost byte and the exponent
         is contained in the next 8 bits. The last 23 bits contain the mantissa. For conditional expressions, the class
         condition cannot be used for COMP-1 or COMPUTATIONAL-1 internal floating-point data items.
```

```

```

> **End of IBM Extension**
> **IBM Extension**

```cobol

```cobol

```cobol
      COMPUTATIONAL-3 or COMP-3 Phrase (Internal Decimal)

         This is the equivalent of PACKED-DECIMAL.
         To improve compilation performance, specify odd numbers of numeric character positions in the picture
         clauses for COMP-3 (packed decimal) items. Internally, the rightmost byte of a packed decimal item
         contains a digit and a sign, and any other bytes contain two digits. If you use the more efficient
         configuration, the compiler does not need to supply the missing digit.
         The contents of the leftmost (unused) digit position of the storage allocated for a packed decimal item
         that contains an even number of digits can change when the value of the item is changed. This might lead
         to unexpected results if, for example, the item is redefined, forms part of a group field, or is used as a key
         to an indexed file.
```

```

```

> **End of IBM Extension**
> **IBM Extension**
COMPUTATIONAL-5 or COMP-5 Phrase (Binary)

These data items are represented in storage as binary data. The data items can contain values up to
the capacity of the native binary representation (2, 4 or 8 bytes), rather than being limited to the value
implied by the number of nines in the picture for the item (as is the case for USAGE BINARY data). When
numeric data is moved or stored into a COMP-5 item, truncation occurs at the binary field size rather than
at the COBOL picture size limit. When a COMP-5 item is referenced, the full binary field size is used in the
operation.

The *NOSTDTRUNC compiler option or the NOSTDTRUNC PROCESS option causes BINARY data items
(USAGE BINARY, COMP-4) to be handled as if they were declared USAGE COMP-5. The only exception is
that unsigned BINARY data items always have a sign bit, so the maximum and minimum values for an
unsigned BINARY data item are the same as for a signed BINARY data item.

The following table shows several picture character strings, the resulting storage representation, and the
range of values for data items described with USAGE COMP-5.

Table 19. Storage Representation for COMP-5 Data Items

Picture                Storage representation                             Numeric values

S9(1) through S9(4)    Binary halfword (2 bytes)                          -32768 through +32767

S9(5) through S9(9)    Binary fullword (4 bytes)                          -2,147,483,648 through

```cobol

```cobol

```cobol
                                                                          +2,147,483,647
```

```

```

S9(10) through S9(18)  Binary doubleword (8 bytes)

```cobol

```cobol

```cobol
                                                                          -9,223,372,036,854,775,808
```

```

```

9(1) through 9(4)      Binary halfword (2 bytes)                          through
9(5) through 9(9)      Binary fullword (4 bytes)                          +9,223,372,036,854,775,807
9(10) through 9(18)    Binary doubleword (8 bytes)

```cobol

```cobol

```cobol
                                                                          0 through 65535

                                                                          0 through 4,294,967,295

                                                                          0 through
                                                                          18,446,744,073,709,551,615
```

```

```

The picture for a COMP-5 data item can specify a scaling factor (that is, decimal positions or implied
integer positions). In this case, the maximal capacities listed in the table above must be scaled
appropriately. For example, a data item described with PICTURE S99V99 COMP-5 is represented in
storage as a binary halfword, and supports a range of values from -327.68 to +327.67.

Usage note: When the ON SIZE ERROR phrase is used on an arithmetic statement and a receiver is
defined with USAGE COMP-5, the maximum value that the receiver can contain is the value implied by
the item's decimal PICTURE character-string. Any attempt to store a value larger than this maximum will
result in a size error condition.
> **End of IBM Extension**
> **IBM Extension**

```cobol

```cobol

```cobol
         For conditional expressions, the class condition cannot be used for external floating-point data items,
         which have a USAGE DISPLAY.
```

```

```

> **End of IBM Extension**
> **IBM Extension**

```cobol

```cobol

```cobol
       External Floating Point (Numeric)

         An external floating point item is a character string which has the following format:
         mantissa sign

              + or - (mandatory)
         mantissa

              A numeric value between 1 and 16 digits in length that may in addition contain either a period (.) to
              denote an explicit decimal point, or a V to denote an implicit decimal point. The decimal point symbol
              may appear in any position of the mantissa.
         E
              A constant that introduces the exponent.
         exponent sign
              + or - (mandatory)
         exponent
              A two- or three-digit numeric value.
```

```

```

> **End of IBM Extension**
INDEX Phrase

A data item defined with the INDEX phrase is an index data item.

An index data item is a 4-byte elementary item (not necessarily connected with any table) that can be
used to save index-name values for future reference. Through a SET statement, an index data item can be
assigned an index-name value.

The index-name value is the displacement, which corresponds to an occurrence number in the table. The
index-name value equals:

  (occurrence-number - 1) * entry length

Any attempt to set an index-name to a value greater than 999 999 999 will leave the index-name value
undefined.

Direct references to an index data item can be made only in a SEARCH statement, a SET statement, a
relation condition, the USING phrase of the Procedure Division header, or the USING phrase of the CALL
statement.

An index data item can be part of a group item referred to in a MOVE statement or an input/output
statement.

An index data item saves values that represent table occurrences, yet is not necessarily defined as part of
any table. Thus, when it is referred to directly in a SEARCH or SET statement, or indirectly in a MOVE or
input/output statement, there is no conversion of values when the statement is executed.

The USAGE IS INDEX clause may be written at any level. If a group item is described with the USAGE IS
INDEX clause, the elementary items within the group are index data items; the group itself is not an index
data item, and the group name may not be used in SEARCH and SET statements or in relation conditions.
The USAGE clause of an elementary item cannot contradict the USAGE clause of a group to which the item
belongs.

An index data item cannot be a conditional variable.

The JUSTIFIED, PICTURE, BLANK WHEN ZERO, SYNCHRONIZED, TYPE, VALUE, or FORMAT clauses
cannot be used to describe group or elementary items described with the USAGE IS INDEX clause.


```cobol

```cobol

```cobol
         If a source program is to be portable to other systems, it must not depend on the content of the index
         data item when stored in external records (since the content is system specific).
```

```

```

> **IBM Extension**

```cobol

```cobol

```cobol
      NATIONAL Phrase

         The NATIONAL phrase defines an item as national. The class and category of the data item depend on the
         picture symbols that are specified in the associated PICTURE clause.
```

```

```

> **End of IBM Extension**
> **IBM Extension**
PROCEDURE-POINTER Phrase

A data item defined with the PROCEDURE-POINTER phrase is a procedure-pointer data item. It is a
16-byte elementary item containing the address of an entry point to an ILE procedure or program object
(*PGM), such as:

 The entry point of the outermost ILE COBOL program (an ILE procedure) in the compilation unit defined
  by the PROGRAM-ID statement

 An entry point of a non-COBOL program, such as an ILE C function (an ILE procedure)
 An entry point of a program (*PGM).

A procedure-pointer data item may only be used in:

 The SET statement
 A relation condition
 The USING phrase of a CALL statement, or the Procedure Division header
 Expressions involving ADDRESS OF and LENGTH OF
 The CALL statement as a target
 The argument on an intrinsic function

Like pointer data items, procedure-pointer data items must be in alignment.

Usage Rules

 The USAGE IS PROCEDURE-POINTER clause cannot be written at level-88.
 In a group item described with the USAGE IS PROCEDURE-POINTER clause, the elementary items

  within the group are procedure-pointer data items (the group itself is not a procedure-pointer).
 The USAGE clause of an elementary item cannot contradict the USAGE clause of a group to which the

  item belongs.
 Procedure-pointer data items can be part of a group that is referred to in a MOVE statement, or an

  input/output statement. However, there is no conversion of values when the statement is executed.

 A procedure-pointer data item can be written to a file, but if you later read the same record containing
  the procedure-pointer, the item will no longer represent a valid address.

 GLOBAL, EXTERNAL, OCCURS, SYNCHRONIZED, and LIKE clauses may be used with USAGE IS
  PROCEDURE-POINTER.

 A procedure-pointer may be the subject or object of a REDEFINES clause.

 A VALUE clause for a procedure-pointer data item can contain only NULL or NULLS.

 JUSTIFIED, PICTURE, TYPE, BLANK WHEN ZERO, and FORMAT clauses cannot describe group or
  elementary items defined with the USAGE IS PROCEDURE-POINTER clause.

 A procedure-pointer data item cannot be a conditional variable, does not belong to any class or
  category, and is ignored in CORRESPONDING operations.
> **End of IBM Extension**
```cobol

```cobol

```cobol
         In the File and Linkage sections, the VALUE clause must be used only in condition-name and type-name
         entries. In the Working-Storage and Local-Storage Sections, the VALUE clause may be used in condition-
         name entries, type-name entries, or in specifying the initial value of any data item. The data item assumes
         the specified value at the beginning of program execution. If the initial value is not explicitly specified, it is
         unpredictable.
```

```

```

VALUE Clause - Format 1 - Literal Value

VALUE Clause - Format 1 - Literal Value

VALUE      literal


```cobol

```cobol

```cobol
       IS
```

```

```

Format 1 specifies the initial value of a data item. Initialization is independent of any BLANK WHEN ZERO
or JUSTIFIED clause specified.

A Format 1 VALUE clause specified in a data description entry that contains, or is subordinate to an
OCCURS clause, causes every occurrence of the associated data item to be assigned the specified value.
Each structure that contains the DEPENDING ON phrase of the OCCURS clause is assumed to contain the
maximum number of occurrences for the purposes of VALUE initialization.

The VALUE clause must not be specified for a data description entry that contains, or is subordinate to, an
entry containing an EXTERNAL clause or a REDEFINES clause. This rule does not apply to condition-name
entries.

If the VALUE clause is specified at the group level, the literal must be a nonnumeric literal or a figurative
constant other than NULL or NULLS. The group area is initialized without consideration for the subordinate
entries within this group. In addition, the VALUE clause must not be specified for subordinate entries
within this group.

For group entries, the VALUE clause must not be specified if the entry also contains a USAGE (other than
USAGE DISPLAY) clause.

The VALUE clause must not conflict with other clauses in the data description entry, or in the data
description of this entry's hierarchy.
> **IBM Extension**
Any VALUE clause associated with COMPUTATIONAL-1 or COMPUTATIONAL-2 (internal floating-point)
items must specify a floating-point literal. The condition-name VALUE phrase must also specify a floating-
point literal. In addition, the figurative constant ZERO and both integer and decimal forms of the zero
literal can be specified in a floating-point VALUE clause or condition-name VALUE phrase.

For more information on floating-point literal values, see "Floating-Point Literals" on page 40.

A VALUE clause cannot be specified for external floating-point items.

A VALUE clause associated with a DBCS item must contain a DBCS literal or the figurative constant SPACE
or SPACES.

A VALUE clause associated with a national character (PIC N) item must contain a non-numeric literal, a
national literal, or the figurative constant SPACE or SPACES.

A VALUE clause associated with a national numeric (PIC 9) item must contain a numeric literal or the
figurative constant ZERO/ZEROS/ZEROES.

A VALUE clause that specifies a national literal can be associated only with a data item of class national.

A VALUE clause that specifies a DBCS literal can be associated only with a data item of class DBCS.

A VALUE clause may be specified in the data description entry for a type-name. Such a VALUE clause
is used to initialize any data name (which is not a type-name), that is defined using a TYPE clause that
references such a type-name. If a VALUE clause is specified in the data description of the subject of a
TYPE clause, any VALUE clause specified in the description of the associated type-name is ignored for this
entry.

A data item cannot contain a VALUE clause if the prior data item contains an OCCURS clause with the
DEPENDING ON phrase. A variably located item cannot contain the VALUE clause.

A VALUE clause associated with a date, time, or timestamp item must be a non-numeric literal. The
literal is aligned according to alignment rules. No formatting of the literal is done to match conversion
specifiers or LOCALE definition, except if the USAGE of the item is PACKED-DECIMAL, in which case the
non-numeric literal is converted to packed.
> **End of IBM Extension**
 The functions of the editing characters in a PICTURE clause are ignored in determining the initial
  appearance of the item described. However, editing characters are included in determining the size of
  the item. Therefore, any editing characters must be included in the literal. For example, if the item is
  defined as PICTURE +999.99 and the value is to be +12.34, then the VALUE clause should be specified
  as VALUE '+012.34'.

 A maximum of 32 767 bytes can be initialized by means of a single VALUE clause. A maximum of 65 472
  bytes can be initialized by all of the VALUE clauses contained within a single program.

VALUE Clause - Format 2 - Condition-Name Value

VALUE Clause - Format 2 - Condition-Name Value

88 condition-name  VALUE


```cobol

```cobol

```cobol
                                         IS

                   VALUES

                                         ARE
```

```

```

literal-1                                           .


```cobol

```cobol

```cobol
                   THROUGH               literal-2

                   THRU
```

```

```

This format associates a value, values, and/or range(s) of values with a condition-name. Each such
condition-name requires a separate level-88 entry. Level-number 88 and condition-name are not part of
the Format 2 VALUE clause itself. They are included in the format only for clarity.

condition-name

```cobol

```cobol

```cobol
     A user-specified name that associates a value with a conditional variable. If the associated conditional
     variable requires subscripts or indexes, each procedural reference to the condition-name must be
     subscripted or indexed as required for the conditional variable.

     Condition-names are tested procedurally in condition-name conditions (see "Conditional
     Expressions" on page 233).
```

```

```

literal-1

```cobol

```cobol

```cobol
     When literal-1 is specified alone, the condition-name is associated with a single value.
```

```

```

literal-1 THROUGH literal-2

```cobol

```cobol

```cobol
     The condition-name is associated with at least one range of values. Whenever the THROUGH phrase is
     used, literal-1 must be less than literal-2.
```

```

```

> **IBM Extension**
If the associated conditional variable is a DBCS data item, all the literals specified for the THROUGH
phrase must be DBCS literals (or the figurative constants SPACE, SPACES). The range of DBCS literals
specified for the THROUGH phrase is based on the binary collating sequence of the hexadecimal values of
the DBCS characters.

If the associated conditional variable is a national data item, all the literals specified for the THROUGH
phrase must be non-numeric literals, national literals (or the figurative constants SPACE, SPACES). The

range of the literals specified for the THROUGH phrase is based on the binary collating sequence of the
hexadecimal values of the national characters.
> **End of IBM Extension**
 A space, a separator comma, or a separator semicolon, must separate successive operands.
 Each entry must end with a separator period.
 The type of literal in a condition-name entry must be consistent with the data type of its conditional

  variable.
> **IBM Extension**
VALUE Clause - Format 3 - NULL Value

VALUE Clause - Format 3 - NULL Value

VALUE 1              NULL


```cobol

```cobol

```cobol
         IS          NULLS
```

```

```

Notes:

```cobol

```cobol

```cobol
    1 IBM Extension
```

```

```

This format assigns an address that is not valid to a pointer data item or a procedure-pointer data item. A
value of NULL is an undefined value.

VALUE IS NULL can only be specified for elementary items described implicitly or explicitly as USAGE IS
POINTER or USAGE IS PROCEDURE-POINTER.
> **End of IBM Extension**
```cobol

```cobol

```cobol
           - They are items subordinate to any item which satisfies the condition in the rules above
           - They are condition-names or index-names associated with data items that satisfy any of the above
               conditions.
```

```

```

> **IBM Extension**

```cobol

```cobol

```cobol
      BY REFERENCE

         The BY REFERENCE phrase applies to all parameters that follow until overridden by another BY
         REFERENCE or BY VALUE phrase.
         When a CALL argument is passed BY CONTENT or by REFERENCE, BY REFERENCE must be specified or
         implied for the corresponding formal parameter on the PROCEDURE DIVISION header.
         BY REFERENCE is the default if neither BY REFERENCE or BY VALUE is specified.
         You can use the BY REFERENCE phrase to pass an internal or external floating-point, DBCS, date, time, or
         timestamp data item.
```

```

```

> **End of IBM Extension**
> **IBM Extension**

```cobol

```cobol

```cobol
      GIVING/RETURNING Phrase

         GIVING and RETURNING are equivalent.

       data-name-2

         Data-name-2 is an output-only parameter. It specifies a data item to be returned as a program result. You
         must define data-name-2 in the LINKAGE or WORKING-STORAGE section. It can not be subscripted or
         reference modified.

         Data-name-2 can be an internal or external floating-point, DBCS, date, time, or timestamp data item.

         When a program returns to its invoker, the value in data-name-2 is implicitly stored into the identifier
         specified in the CALL RETURNING phrase.

         The existence of the RETURNING phrase has no effect on the setting of the RETURN-CODE special
         register.

         If the calling program is COBOL, it must specify the GIVING/RETURNING phrase of the CALL statement.
         In addition, data-name-2 and the corresponding CALL RETURNING identifier in the calling program must
         have the same number of character positions and must be of the same USAGE clause, SIGN clause and
         category.

         Do not use the PROCEDURE DIVISION RETURNING phrase in main programs. The results are
         unpredictable. You should only specify the PROCEDURE DIVISION RETURNING phrase on called
         subprograms. For main programs, use the RETURN-CODE special register to return a value to the
         operating environment.

         Items referenced in the RETURNING/GIVING phrase of the PROCEDURE DIVISION header cannot contain
         the TYPE phrase.

       ADDRESS OF special register

         For information about this special register, see page "ADDRESS OF Special Register" on page 132.
```

```

```

> **End of IBM Extension**
ALPHABETIC

```cobol

```cobol

```cobol
     The data item referenced by the identifier consists entirely of any combination of the lowercase or
     uppercase alphabetic characters A through Z, and the space.
```

```

```

ALPHABETIC-LOWER

```cobol

```cobol

```cobol
     The data item referenced by the identifier consists entirely of any combination of the lowercase
     alphabetic characters a through z, and the space.
```

```

```

ALPHABETIC-UPPER

```cobol

```cobol

```cobol
     The data item referenced by the identifier consists entirely of any combination of the uppercase
     alphabetic characters A through Z, and the space.
```

```

```

class-name

```cobol

```cobol

```cobol
     The data item referenced by the identifier consists entirely of the characters listed in the definition of
     class-name in the SPECIAL-NAMES paragraph.

     The class-name test must not be used with an identifier described as numeric.
```

```

```

> **IBM Extension**
NATIONAL

```cobol

```cobol

```cobol
     Identifier consists entirely of NATIONAL characters, with the following rules:

      For NATIONAL data items, the identifier being tested must be described explicitly or implicitly as
       USAGE NATIONAL.

      A range check is performed on the data portion of the item for valid NATIONAL character
       representation. The valid ranges are X'0000' through X'D7FF' and X'E000' through X'FFFF'.
```

```

```

DBCS

```cobol

```cobol

```cobol
     Identifier consists entirely of DBCS characters, with the following rules:

      For DBCS data items, the identifier being tested must be described explicitly or implicitly as USAGE
       DISPLAY-1.

      A range check is performed on the data portion of the item for valid DBCS character representation.
       The valid range is X'41' through X'FE' for both bytes. X'4040' is a DBCS blank.
```

```

```

KANJI

```cobol

```cobol

```cobol
     Identifier consists entirely of DBCS characters, with the following rules:

      For DBCS data items, the identifier being tested must be described explicitly or implicitly as USAGE
       DISPLAY-1.

      A range check is performed on the data portion of the item for valid DBCS character representation.
       The valid range is X'41' through X'7F' for the first byte, and X'41' through X'FE' for the second byte.
       X'4040' is a DBCS blank.
```

```

```

> **End of IBM Extension**
Table 22 on page 235 shows valid forms of the class test.

Table 22. Valid Forms of the Class Test

Type of Identifier    Valid Forms of the Class Test

Alphabetic            ALPHABETIC                     NOT ALPHABETIC

```cobol

```cobol

```cobol
                      ALPHABETIC-LOWER               NOT ALPHABETIC-LOWER
                      ALPHABETIC-UPPER               NOT ALPHABETIC-UPPER
                      class-name                     NOT class-name
```

```

```

Alphanumeric,         ALPHABETIC                     NOT ALPHABETIC
Alphanumeric-edited,  ALPHABETIC-LOWER               NOT ALPHABETIC-LOWER
or Numeric-edited     ALPHABETIC-UPPER               NOT ALPHABETIC-UPPER

```cobol

```cobol

```cobol
                      NUMERIC                        NOT NUMERIC
                      class-name                     NOT class-name
```

```

```

External-Decimal      NUMERIC                        NOT NUMERIC
Internal-Decimal


```cobol

```cobol

```cobol
                                                     Procedure Division 235
```

```

```

Table 22. Valid Forms of the Class Test (continued)

Type of Identifier             Valid Forms of the Class Test


```cobol

```cobol

```cobol
              IBM Extension    NUMERIC                           NOT NUMERIC
                               ALPHABETIC                        NOT ALPHABETIC
```

```

```

National                       ALPHABETIC-LOWER                  NOT ALPHABETIC-LOWER
National-edited                ALPHABETIC-UPPER                  NOT ALPHABETIC-UPPER

```cobol

```cobol

```cobol
                               NATIONAL                          NOT NATIONAL
```

```

```

> **End of IBM Extension**
Condition-Name Condition

A condition-name condition tests a conditional variable to determine whether its value is equal to any
value(s) associated with the condition-name.
Condition-Name Condition - Format


```cobol

```cobol

```cobol
     condition-name
```

```

```

A condition-name is used in conditions as an abbreviation for the relation condition. The rules for
comparing a conditional variable with a condition-name value are the same as those specified for relation
conditions.

If the condition-name has been associated with a range of values (or with several ranges of values), the
conditional variable is tested to determine whether or not its value falls within the range(s), including the
end values. The result of the test is true if one of the values corresponding to the condition-name equals
the value of its associated conditional variable.
> **IBM Extension**
Condition-names with floating-point, NATIONAL, and DBCS values are allowed.
> **End of IBM Extension**
IS NOT EQUAL TO                          IBM Extension

```cobol

```cobol

```cobol
     IS NOT =
```

```

```

IS GREATER THAN OR EQUAL TO

```cobol

```cobol

```cobol
     IS >=
```

```

```

IS LESS THAN OR EQUAL TO

```cobol

```cobol

```cobol
     IS <=
```

```

```

IS NOT GREATER THAN OR EQUAL TO

```cobol

```cobol

```cobol
     IS NOT >=
```

```

```

IS NOT LESS THAN OR EQUAL TO

```cobol

```cobol

```cobol
     IS NOT <=
```

```

```

DBCS Items

DBCS data items and literals can be used with all relational operators. Comparisons (between two DBCS
items only) are based on the binary collating sequence of the hexadecimal values of the DBCS characters.
If the items are not of the same length, the smaller item is padded with DBCS spaces to the right.
> **End of IBM Extension**
> **IBM Extension**
Procedure-pointer Data Items

Procedure-pointer data items are items defined explicitly as USAGE IS PROCEDURE-POINTER.

Only EQUAL and NOT EQUAL are allowed as relational operators when you specify procedure-pointer data
items. The operands are equal if the two addresses used in the comparison would both result in the same
storage location.

This relation condition is allowed in IF, PERFORM, EVALUATE, and SEARCH Format 1 statements. It is not
allowed in SEARCH Format 2 (SEARCH ALL) statements, because there is not a meaningful ordering that
can be applied to procedure-pointer data items.

Procedure-Pointer Comparison - Format

identifier-1                           EQUAL

NULL          IS              NOT                                               TO
NULLS                                                                     =

identifier-2

```cobol

```cobol

```cobol
    NULL
```

```

```

   NULLS

identifier-1, identifier-2

```cobol

```cobol

```cobol
     Must be described as USAGE IS PROCEDURE-POINTER (see "PROCEDURE-POINTER Phrase" on page
     219 for more information).
```

```

```

NULL(S)

```cobol

```cobol

```cobol
     Used only if the other operand is defined as USAGE IS PROCEDURE-POINTER. NULL=NULL is not
     allowed.
```

```

```

> **End of IBM Extension**
```cobol

```cobol

```cobol
         If either of the operands is a group item, the nonnumeric comparison rules, discussed above, apply. In
         addition to those rules:

          If the nonnumeric operand is a literal or an elementary data item, the numeric operand is treated as
           though it were moved to an alphanumeric elementary data item of the same size, and the contents of
           this alphanumeric data item were then compared with the nonnumeric operand.

          If the nonnumeric operand is a group item, the numeric operand is treated as though it were moved
           to a group item of the same size, and the contents of this group item were compared then with the
           nonnumeric operand.

           (See "MOVE Statement" on page 356.)
```

```

```

> **IBM Extension**
Comparing Boolean Operands

Boolean operands are used only in the [NOT] EQUAL TO relation condition. Boolean operands cannot be
compared to non-Boolean operands. Boolean data items and literals must be one position in length. Two
Boolean operands are equal if they both have a value of Boolean 1 or Boolean 0.
> **End of IBM Extension**
> **IBM Extension**
Comparing National Operands

An operand of class NATIONAL may be compared to another operand of class NATIONAL. The result of
such a comparison is based on the binary collating sequence of the hexadecimal values of the UCS-2
character set. If two operands have unequal size, the shorter one is padded to the right with the padding
character specified in the Padding Character compile option or the equvilant process option. The default
is the UCS-2 double-byte space character (NX"3000").
> **End of IBM Extension**
> **IBM Extension**
Comparing Date-Time Operands

If an item of class date-time is compared to a nonnumeric operand (except for numeric-edited operands),
the date-time item is treated as if it were nonnumeric.

During the comparison of an item of class date-time to an numeric-edited or numeric operand, the date-
time item is de-edited. De-editing results in a numeric integer. This numeric integer is then numerically
compared with the other operand.

During the comparison of one date-time item with another, the items are first converted to a common
date, time, or timestamp format, and then compared. Characters that are part of a format literal, but
which are not conversion specifiers (for example the / or - characters), have no effect on a date-time
comparison.


```cobol

```cobol

```cobol
                                                                                                               Procedure Division 243
```

```

```

When comparing a date item to a timestamp item, only the date portion of the timestamp is considered.
When comparing a time item to a timestamp item, only the time portion of the timestamp is considered.
> **End of IBM Extension**
 In the comparison of an index data item with an index-name or another index data item, the actual
  values are compared without conversion. Results of any other comparison involving an index data item
  are undefined.

Table 25 on page 244 shows valid comparisons involving index-names and index data items.

Table 25. Comparisons Involving Index Names and Index Data Items

Operands    Index-Name        Index Data           Data-Name      Literal       Arithmetic
Compared                      Item                                              Expression

```cobol

```cobol

```cobol
                                                                  Compare
```

```

```

Index-Name  Compare           Compare              Compare        occurrence    Compare

```cobol

```cobol

```cobol
            occurrence        without              occurrence     number with   occurrence
            number            conversion           number with    literal       number with
                                                   data-name                    arithmetic
                                                                                expression
```

```

```

Index Data  Compare           Compare              Not permitted Not permitted
Item        without           without                                           Not permitted

```cobol

```cobol

```cobol
            conversion        conversion
```

```

```

Sign Condition

The sign condition determines whether or not the algebraic value of a numeric operand is greater than,
less than, or equal to zero.

Sign Condition - Format

operand-1                                POSITIVE


```cobol

```cobol

```cobol
            IS           NOT             NEGATIVE

                                          ZERO
```

```

```

operand

```cobol

```cobol

```cobol
     Must be defined as a numeric identifier, or it must be defined as an arithmetic expression that
     contains at least one reference to an identifier.
```

```

```

> **IBM Extension**

```cobol

```cobol

```cobol
     The operand can be defined as a floating-point identifier.
```

```

```

> **End of IBM Extension**
Table 30. Types of Imperative Statements (continued)

Type                 Imperative Statement

Ending               STOP RUN

```cobol

```cobol

```cobol
                     EXIT PROGRAM

                     GOBACK                               IBM Extension
```

```

```

> **End of IBM Extension**
Ordering             MERGE

```cobol

```cobol

```cobol
                     RELEASE
                     RETURN
                     SORT
```

```

```

Procedure Branching  ALTER

```cobol

```cobol

```cobol
                     EXIT
                     GO TO
                     PERFORM
```

```

```

Subprogram Linkage   CALL7

```cobol

```cobol

```cobol
                     CANCEL
```

```

```

Table Handling       SET

Notes to Table 30 on page 250:

1


```cobol

```cobol

```cobol
     Without the ON SIZE ERROR or NOT ON SIZE ERROR phrase.
```

```

```

2


```cobol

```cobol

```cobol
     Without the NOT ON OVERFLOW or ON OVERFLOW phrase.
```

```

```

3


```cobol

```cobol

```cobol
     Without the INVALID KEY or NOT INVALID KEY phrase.

                                                                            Procedure Division 251
```

```

```

4


```cobol

```cobol

```cobol
     Without the AT END, NOT AT END, INVALID KEY, NO DATA, or NOT INVALID KEY phrase.
```

```

```

5


```cobol

```cobol

```cobol
     Without the INVALID KEY, NOT INVALID KEY, END-OF-PAGE, or NOT END-OF-PAGE phrase.
```

```

```

6


```cobol

```cobol

```cobol
     Without the ON EXCEPTION or NOT ON EXCEPTION phrase.
```

```

```

7


```cobol

```cobol

```cobol
     Without the ON OVERFLOW, ON EXCEPTION, or NOT ON EXCEPTION phrase.
```

```

```

Conditional Statements

A conditional statement specifies that the truth value of a condition is to be determined, and that the
subsequent action of the object program is dependent on this truth value. (See "Conditional Expressions"
on page 233.)

Figure 15 on page 252 lists COBOL statements that are conditional, or that become conditional when
a condition is included (for example: ON SIZE ERROR, or ON OVERFLOW) and the statement is not
terminated by its explicit scope terminator.

Arithmetic                               Ordering

ADD...ON SIZE ERROR                      RETURN...AT END

ADD...NOT ON SIZE ERROR                  RETURN...NOT AT END

COMPUTE...ON SIZE ERROR

COMPUTE...NOT ON SIZE ERROR

DIVIDE...ON SIZE ERROR

DIVIDE...NOT ON SIZE ERROR

MULTIPLY...ON SIZE ERROR

MULTIPLY...NOT ON SIZE ERROR

SUBTRACT...ON SIZE ERROR

SUBTRACT...NOT ON SIZE ERROR

Data Manipulation                        Subprogram Linkage

STRING...ON OVERFLOW                     CALL...ON OVERFLOW

STRING...NOT ON OVERFLOW                 CALL...ON EXCEPTION

UNSTRING...ON OVERFLOW                   CALL...NOT ON EXCEPTION

UNSTRING...NOT ON OVERFLOW

[IBM Extension] XML GENERATE...ON EXCEPTION

XML GENERATE...NOT ON EXCEPTION

XML PARSE...ON EXCEPTION

XML PARSE...NOT ON EXCEPTION [End of IBM Extension]

Decision                                 Table Handling

IF                                       SEARCH...WHEN

EVALUATE

Input/Output

ACCEPT...ON EXCEPTION                    READ...NO DATA

ACCEPT...NOT ON EXCEPTION                REWRITE...INVALID KEY

DELETE...INVALID KEY                     REWRITE...NOT INVALID KEY

DELETE...NOT INVALID KEY                 START...INVALID KEY

DISPLAY...ON EXCEPTION                   START...NOT INVALID KEY

DISPLAY...NOT ON EXCEPTION               WRITE...AT END~OF~PAGE

READ...AT END                            WRITE...NOT AT END~OF~PAGE

READ...NOT AT END                        WRITE...INVALID KEY

READ...INVALID KEY                       WRITE...NOT INVALID KEY

READ...NOT INVALID KEY

Figure 15. Conditional Statements

Delimited Scope Statements

A delimited scope statement uses an explicit scope terminator to turn a conditional statement into an
imperative statement; the resulting imperative statement can then be nested. Explicit scope terminators
may also be used to terminate the scope of an imperative statement. Explicit scope terminators are
provided for all COBOL verbs that may have conditional phrases.

Unless explicitly specified otherwise, a delimited scope statement may be specified wherever an
imperative statement is allowed by the rules of the language.

Explicit Scope Terminators

An explicit scope terminator marks the end of certain Procedure Division statements. A conditional
statement that is delimited by its explicit scope terminator is considered an imperative statement and
must follow the rules for imperative statements.

The following are explicit scope terminators:

END-ACCEPT        END-PERFORM
END-ADD           END-READ
END-CALL          END-RETURN
END-COMPUTE       END-REWRITE
END-DELETE        END-SEARCH
END-DISPLAY       END-START
END-DIVIDE        END-STRING
END-EVALUATE      END-SUBTRACT
END-IF            END-UNSTRING
END-MULTIPLY      END-WRITE

END-XML                             IBM Extension
> **End of IBM Extension**
```cobol

```cobol

```cobol
                                                      Procedure Division 253
      Statement Operations

         COBOL statements perform the following types of operations:

          Arithmetic
          Data manipulation
          Input/output
          Ordering
          Subprogram linkage
          Table handling
          Procedure branching

       Common Phrases and Concepts

         There are several phrases and concepts common to arithmetic and data manipulation statements:

          CORRESPONDING phrase
          GIVING phrase
          ROUNDED phrase
          SIZE ERROR phrase
          Overlapping operands

         CORRESPONDING Phrase

         The CORRESPONDING phrase (CORR) allows ADD, SUBTRACT, and MOVE operations to be performed on
         elementary data items of the same name if the group items to which they belong are specified.

         Both identifiers following the keyword CORRESPONDING must be group items. In this discussion, these
         identifiers are referred to as identifier-1 and identifier-2.

         A pair of data items (subordinate items), one from identifier-1 and one from identifier-2, correspond if the
         following conditions are true:

          In an ADD or SUBTRACT statement, both of the data items are elementary numeric data items. Other
           data items are ignored.

          In a MOVE statement, at least one of the data items is an elementary item, and the move is permitted by
           the move rules.

          The two subordinate items have the same name and the same qualifiers up to but not including
           identifier-1 and identifier-2.

          The subordinate items are not identified by the keyword FILLER.
          Neither identifier-1 nor identifier-2 is described as a level 66 or 88 item, nor is the usage of either

           item INDEX, POINTER, or PROCEDURE-POINTER. Neither identifier-1 nor identifier-2 can be reference
           modified. The name of the data item must be unique after application of the implied qualifiers.
          The subordinate items do not include a REDEFINES, RENAMES, OCCURS, USAGE IS INDEX, USAGE IS
           POINTER, or USAGE IS PROCEDURE-POINTER clause in their descriptions; if such a subordinate item is
           a group, the items subordinate to it are also ignored.

           However, identifier-1 and identifier-2 themselves may contain or be subordinate to items containing a
           REDEFINES or OCCURS clause in their descriptions.
          Identifier-1 and identifier-2 can be subordinate to a FILLER item.

           For example, if two data hierarchies are defined as follows:

                05 ITEM-1 OCCURS 6 INDEXED BY X.
                    10 ITEM-A PIC S9(3).
                    10 ITEM-B PIC 99V9.
                    10 ITEM-C PIC X(4).
```

```

```

   10 ITEM-D  REDEFINES ITEM-C PIC   9(4).
   10 ITEM-E  PIC 9(4) USAGE COMP.
   10 ITEM-F  USAGE INDEX.
   10 ITEM-G  PIC X(4).
05 ITEM-2.
   10 ITEM-A  PIC 99.         COMP.
   10 ITEM-B  PIC 9V9.
   10 ITEM-C  PIC A(4).
   10 ITEM-D  PIC 9(4).
   10 ITEM-E  PIC 9(9) USAGE
   10 ITEM-F  USAGE INDEX.
   10 ITEM-G  PIC X(4).

Then, if ADD CORR ITEM-2 TO ITEM-1(X) is specified,

- ITEM-A and ITEM-A(X); ITEM-B and ITEM-B(X); ITEM-E and ITEM-E(X) are considered to be
   corresponding and are added together

- ITEM-C and ITEM-C(X); ITEM-G and ITEM-G(X) are not included, because they are not numeric
- ITEM-D and ITEM-D(X) are not included, because ITEM-D(X) includes a REDEFINES clause in its data

   description.
- ITEM-F and ITEM-F(X) are not included, because they are defined as USAGE IS INDEX

When you use the (default) *PRTCORR compiler option or the PRTCORR option of the PROCESS
statement, the compiler inserts comment lines in the compiler listing after each statement that contains
the CORRESPONDING phrase. These comment lines, which print immediately before the next valid source
statement, identify the elementary items that are affected within the groups named.

GIVING Phrase

The data item referenced by the identifier that follows the word GIVING is set to the calculated result
of the arithmetic operation. Because this identifier is not involved in the computation, it may be a
numeric-edited item.

Giving Phrase - Format

GIVING        identifier-1


```cobol

```cobol

```cobol
                              ROUNDED
```

```

```

ROUNDED Phrase

After decimal point alignment, the number of places in the fraction of the result of an arithmetic operation
is compared with the number of places provided for the fraction of the resultant identifier.

When the size of the fractional result exceeds the number of places provided for its storage, truncation
occurs unless ROUNDED is specified. When ROUNDED is specified, the least significant digit of the
resultant identifier is increased by 1 whenever the most significant digit of the excess is greater than or
equal to 5. The maximum number of digits that can be accurately rounded is 62.

When the resultant identifier is described by a PICTURE clause containing rightmost Ps, and when the
number of places in the calculated result exceeds the number of integer positions specified, rounding or
truncation occurs, relative to the rightmost integer position for which storage is allocated.
> **IBM Extension**
In a floating-point arithmetic operation, the ROUNDED phrase has no effect; the result of a floating-point
operation is always rounded. For more information on floating-point arithmetic expressions, see the IBM
Rational Development Studio for i: ILE COBOL Programmer's Guide.
> **End of IBM Extension**
From each operand, you can determine the number of decimal digits in the composite of operands. The
composite of operands is a hypothetical data item resulting from aligning the operands at the decimal
point and then superimposing them on one another.
For example, assume that each item is defined as follows in the Data Division:

  A PICTURE 9(7)V9(5).
  B PICTURE 9(11)V99.
  C PICTURE 9(12)V9(3).

If the following statement is executed, the composite of operands consists of 17 decimal digits:

  ADD A B TO C

It has the following implicit description:

  Composite-of-Operands PICTURE 9(12)V9(5).

If the composite of operands is 18 digits or less, enough places are carried so that no significant digits are
lost during execution.
> **IBM Extension**
When the (default) compiler option *NOEXTEND or the PROCESS statement option NOEXTEND is
specified, the composite of operands can have a maximum length of 30 decimal digits.
The composite of operands can have a maximum length of 31 decimal digits when the arithmetic mode
compiler option *EXTEND31 or PROCESS statement option EXTEND31 is specified.
The composite of operands can have a maximum length of 34 decimal digits when the arithmetic mode
compiler option *EXTEND31FULL or PROCESS statement option EXTEND31FULL is specified.
The composite of operands can have a maximum length of 63 decimal digits when the arithmetic mode
compiler option *EXTEND63 or PROCESS statement option EXTEND63 is specified.
Note: If the composite of operands exceeds the specified maximum, significant digits may be lost during
execution.
> **End of IBM Extension**
> **IBM Extension**

```cobol

```cobol

```cobol
                                         34
```

```

```

> **End of IBM Extension**
The following list shows how the composite of operands is determined for arithmetic statements:

Statement

```cobol

```cobol

```cobol
     Determination of the Composite of Operands
```

```

```

ADD

```cobol

```cobol

```cobol
     Superimposing all operands in a given statement (except those following the word GIVING)
```

```

```

COMPUTE

```cobol

```cobol

```cobol
     Restriction does not apply
```

```

```

DIVIDE

```cobol

```cobol

```cobol
     Superimposing all receiving data items, except the REMAINDER data item
```

```

```

MULTIPLY

```cobol

```cobol

```cobol
     Superimposing all receiving data items
```

```

```

SUBTRACT

```cobol

```cobol

```cobol
     Superimposing all operands in a given statement (except those following the word GIVING)
```

```

```

In all arithmetic statements, it is important to define data with enough digits and decimal places to ensure
the desired accuracy in the final result. For more information on arithmetic precision, see "Appendix B.
Intermediate Results and Arithmetic Precision" on page 583.

Multiple Results

When an arithmetic statement has multiple results, execution conceptually proceeds as follows:

 The statement performs all arithmetic operations to find the result to be placed in the receiving items,
  and stores that result in a temporary location.

 A sequence of statements transfers or combines the value of this temporary result with each single
  receiving field. The statements are considered to be written in the same left-to-right order as the
  multiple results are listed.

For example, executing the following statement:

  ADD A, B, C, TO C, D(C), E.

is equivalent to executing the following series of statements:

  ADD A, B, C GIVING TEMP.
  ADD TEMP TO C.
  ADD TEMP TO D(C).
  ADD TEMP TO E.

In the above example, TEMP is a compiler-supplied temporary result field. When the addition operation
for D(C) is performed, the subscript C contains the new value of C.

Note: Intermediate results generated during the execution of arithmetic statements are system-specific
and can affect program portability. Use of the individual arithmetic statements ADD, SUBTRACT,
MULTIPLY, and DIVIDE, rather than COMPUTE, reduces the risk of getting inconsistent results.

Data Manipulation Statements

The following COBOL statements move and inspect data: ACCEPT, INITIALIZE, INSPECT, MOVE, READ,
RELEASE, RETURN, REWRITE, SET, STRING, UNSTRING, and WRITE.
> **IBM Extension**
XML PARSE, XML GENERATE.
> **End of IBM Extension**
 For a sequential access READ statement, or a dynamic access READ NEXT statement, the following

  considerations apply:

  - If an OPEN or START statement positioned the file position indicator, the record identified by the file

```cobol

```cobol

```cobol
      position indicator is made available. If this record no longer exists, the next existing record is made
      available.
```

```

```

  - If a previous READ statement positioned the file position indicator, the file position indicator is

```cobol

```cobol

```cobol
      updated to point to the next existing record in the file; that record is then made available.
```

```

```

> **IBM Extension**
 For a dynamic access READ FIRST statement, the file position indicator is positioned to point to the first
  record in the file; that record is then made available.

 For a dynamic access READ LAST statement, the file position indicator is positioned to point to the last
  record in the file; that record is then made available.

 For a dynamic access READ PRIOR statement, the file position indicator is positioned to point to the
  previous existing record in the file; that record is then made available.
> **End of IBM Extension**
```cobol

```cobol

```cobol
                                                                                                               Procedure Division 261
          The START statement positions the file position indicator to the first record in the file that satisfies the
           implicit or explicit comparison specified in the START statement.

         The concept of the file position indicator has no meaning for files with an access mode of random or for
         TRANSACTION files.
```

```

```

> **IBM Extension**

```cobol

```cobol

```cobol
         DB-FORMAT-NAME Special Register
         After the execution of an input/output statement, for a FORMATFILE or DATABASE file, the DB-FORMAT-
         NAME special register is modified according to the following rules:
          After completion of a successful READ, WRITE, REWRITE, START, or DELETE operation, the record

           format name used in the I-O operation is implicitly moved to the special register.
          After an unsuccessful input/output operation, DB-FORMAT-NAME contains the record format name

           used in the last successful input/output operation.
          DB-FORMAT-NAME is implicitly defined as PICTURE X(10) and GLOBAL in the outermost program.
         You may specify the DB-FORMAT-NAME special register in a function whenever an alphanumeric
         argument is allowed.
```

```

```

> **End of IBM Extension**
Format 1 - Data Transfer

ACCEPT Statement - Format 1 - Data Transfer

ACCEPT identifier-1


```cobol

```cobol

```cobol
                               FROM    mnemonic-name       END-ACCEPT 1
                                     environment-name 1
```

```

```

Notes:

```cobol

```cobol

```cobol
    1 IBM Extension
```

```

```

Format 1 transfers data from an input device into identifier-1. Incoming data is transferred as a character
string aligned on the leftmost character position. No data conversion will occur. If the size of identifier-1 is
greater than the record length of the input device, then additional data will be requested after the transfer
of one record has been completed. The additional data will be transferred into identifier-1 starting at the
position immediately to the right of the last character previously transferred from the device. This process
will continue until identifier-1 has been filled. If on any transfer the device record holds more characters
than are needed to fill identifer-1, then the excess data will be truncated.

Since all data is transferred as a character string, identifier-1 will normally be defined, explicitly or
implicitly, with usage DISPLAY. The ACCEPT statement will, however, handle data in other formats,
provided it is possible to enter the data on the input device in a format that corresponds to the internal
representation of identifier-1.

Format 1 is useful for exception situations in a program when operator intervention (to supply a given
message, code, or exception indicator) is required. The operator must, of course, be supplied with the
appropriate messages with which to reply.

identifier-1

```cobol

```cobol

```cobol
     The receiving data item.
```

```

```

> **IBM Extension**
If the description of identifier-1 contains a TYPE clause, the type-name referenced in that clause must
be elementary.
> **End of IBM Extension**
> **IBM Extension**
Identifier-1 may also be defined as a NATIONAL item. The data accepted will be converted from the
code set specified by the job's current CCSID.
> **End of IBM Extension**
mnemonic-name

```cobol

```cobol

```cobol
     Must be specified in the SPECIAL-NAMES paragraph, where it will be associated with an environment-
     name that refers to an input device. The input device can be the workstation used by an interactive
     job, the job input stream of a batch job, or the system operator's console.

                                                           Procedure Division 263
```

```

```

> **IBM Extension**
environment-name

```cobol

```cobol

```cobol
     The environment-name CONSOLE or SYSIN may be specified in place of a mnemonic-name.
```

```

```

> **End of IBM Extension**
Format 2 accesses the current date and time of day, as carried by the system. This can be useful in
identifying when a particular run of an object program was executed. It can also be used to supply the
date in headings and footings.

Note: The current date and time are also accessible using the CURRENT-DATE Intrinsic Function (see
"CURRENT-DATE" on page 501).

DATE, DAY, DAY-OF-WEEK, and TIME

The conceptual data items DATE, DAY, DAY-OF-WEEK, and TIME implicitly have USAGE DISPLAY.

DATE (Without the YYYYMMDD Phrase)

```cobol

```cobol

```cobol
     Has the implicit PICTURE 9(6).

                                                           Procedure Division 265
              The sequence of data elements (from left to right) is:

                    2 digits for year of century
                    2 digits for month of year
                    2 digits for day of month

              Thus, 16 November 1963 is expressed as:

                    631116
```

```

```

> **IBM Extension**

```cobol

```cobol

```cobol
         DATE (With the YYYYMMDD Phrase)

              Has the implicit PICTURE 9(8).
              The sequence of data elements (from left to right) is:

                    4 digits for year in the Gregorian calendar
                    2 digits for month of year
                    2 digits for day of month

              Thus, 16 November 1963 is expressed as:

                    19631116
```

```

```

> **End of IBM Extension**
```cobol

```cobol

```cobol
         DAY-OF-WEEK

              Has the implicit PICTURE 9(1).
              The single data element represents the day of the week thus:

                    1 represents Monday
                    2 represents Tuesday
                    3 represents Wednesday
                    4 represents Thursday
                    5 represents Friday
                    6 represents Saturday
                    7 represents Sunday

     Thus Thursday is expressed as: 4
```

```

```

TIME


```cobol

```cobol

```cobol
     Has the implicit PICTURE 9(8).
     The sequence of data elements (from left to right) is:

        2 digits for hour of day
        2 digits for minute of hour
        2 digits for second of minute
        2 digits for hundredths of second

     Thus 12.25 seconds after 2:41 PM is expressed as:

        14411225
```

```

```

> **IBM Extension**
Format 3 - Feedback

This format is used to transfer feedback information from an active file to the identifier.
ACCEPT Statement - Format 3 - Feedback


```cobol

```cobol

```cobol
     ACCEPT identifier-1 FROM mnemonic-name
                                                                                               FOR file-name-1

                     END-ACCEPT 1
```

```

```

Notes:

```cobol

```cobol

```cobol
    1 IBM Extension
```

```

```

Identifier-1 can be any fixed-length group item or an elementary alphabetic, alphanumeric, or external
decimal item. Identifier-1 cannot be a date-time item. If the description of identifier-1 contains a TYPE
clause, the type-name referenced in that clause must be elementary.
Identifier-1 can also be an internal or external floating-point data item.
File-name-1 must be defined in an FD entry, and must be open prior to the execution of the ACCEPT
statement. If file-name-1 is not open, the contents of identifier-1 remain unchanged.
The FROM phrase specifies a mnemonic-name that must be associated with an environment-name of
OPEN-FEEDBACK or I-O-FEEDBACK in the SPECIAL-NAMES paragraph.
When the FOR phrase is specified, the feedback information is from the file specified in the phrase. When
the FOR phrase is not specified, the feedback information is from the last file opened or used in an input
or output operation of the current program.
See IBM Rational Development Studio for i: ILE COBOL Programmer's Guide for a discussion of the
I-O-FEEDBACK and OPEN-FEEDBACK areas. For a layout and description of the fields contained in the
feedback areas, see the Db2 for i section of the Database and File Systems category in the IBM i
Information Center at this Web site - http://www.ibm.com/systems/i/infocenter/.
> **End of IBM Extension**
> **IBM Extension**
Format 5 - Program Initialization Parameters

You use this format to transfer data from the PIP (Program Initialization Parameters) data area into the
identifier.

ACCEPT Statement - Format 5 - PIP Data Area


```cobol

```cobol

```cobol
     ACCEPT identifier-1 FROM mnemonic-name

                EXCEPTION imperative-statement-1
```

```

```

ON

NOT      EXCEPTION imperative-statement-2             END-ACCEPT


```cobol

```cobol

```cobol
     ON
```

```

```

This format only applies when you associate the mnemonic-name in the SPECIAL-NAMES paragraph with
the environment-name PIP-DATA.

The move into identifier-1 takes place according to the rules for the MOVE statement for a group move
without the CORRESPONDING phrase. Identifier-1 cannot be a date-time item. If the description of
identifier-1 contains a TYPE clause, the type-name referenced in that clause must be elementary.

Identifier-1 can be an internal or external floating-point data item.

If the PIP data area exists, the job is a prestart job, and any imperative statement specified in the NOT ON
EXCEPTION phrase is processed.

If the PIP data area does not exist, the job is not a prestart job, and any imperative statement specified in
the ON EXCEPTION phrase is processed. If the PIP data area does not exist, the job is not a prestart job,
and any imperative statement specified in the ON EXCEPTION phrase is processed. In the absence of the
ON EXCEPTION phrase, a run-time message is issued if the PIP data area does not exist.

The END-ACCEPT explicit scope terminator serves to delimit the scope of the ACCEPT statement. END-
ACCEPT permits a conditional ACCEPT statement to be nested in another conditional statement. END-
ACCEPT may also be used with an imperative ACCEPT statement. For more information, see "Delimited
Scope Statements" on page 252.

Note that you cannot update the PIP data area using COBOL. For more information about the PIP
data area, see the IBM Rational Development Studio for i: ILE COBOL Programmer's Guide and the CL
Programming book.
> **End of IBM Extension**
> **IBM Extension**
Workstation I/O

An ACCEPT statement is considered an extended ACCEPT statement if it:

 has an AT phrase, or
 has a FROM phrase with the CRT option, or
 has a MODE IS BLOCK phrase, or
 has a WITH phrase, or
 has an ON EXCEPTION phrase or a NOT ON EXCEPTION phrase, (and PIP-DATA is not specified for

  mnemonic-name), or
 does not have a FROM phrase, but CONSOLE IS CRT is specified in the SPECIAL-NAMES paragraph.

An ACCEPT statement is considered a standard ACCEPT statement if it:

 has a FROM phrase (other than FROM CRT) and CONSOLE IS CRT is specified in the SPECIAL-NAMES
  paragraph, or

 does not have a FROM phrase and CONSOLE IS CRT is not specified.

ACCEPT Statement - Format 7 - Workstation I/O

ACCEPT identifier-1


```cobol

```cobol

```cobol
                                                 line-column-phrase

                                                 FROM CRT

                                           MODE               BLOCK

                                                 IS

                                                 with-phrase

                EXCEPTION imperative-statement-1
```

```

```

ON


```cobol

```cobol

```cobol
                     NOT                   EXCEPTION imperative-statement-2  END-ACCEPT
                                       ON
```

```

```

line-column-phrase


```cobol

```cobol

```cobol
                AT            LINE               NUMBER               identifier-2
                            COLUMN                                     integer-1
```

```

```

with-phrase                                 identifier-3

```cobol

```cobol

```cobol
                               COL           integer-2
                                    AT
```

```

```

WITH                                        AUTO


```cobol

```cobol

```cobol
                                            AUTO-SKIP

                                            BELL

                                            BEEP

                                            BLINK

                                            FULL

                                        LENGTH-CHECK

                                            HIGHLIGHT

                                            REQUIRED

                                        EMPTY-CHECK

                                        REVERSE-VIDEO

                                            SECURE

                                            NO-ECHO

                                            UNDERLINE

                                        RIGHT-JUSTIFY

                                            SPACE-FILL

                                        TRAILING-SIGN

                                            UPDATE

                                            ZERO-FILL

                            SIZE                        identifier-4

                                        IS              integer-3

                    PROMPT 1                                  identifier-5

                                        CHARACTER IS                  literal-1

                    FOREGROUND-COLOR 1                                integer-4

                    FOREGROUND-COLOUR                     IS

                    BACKGROUND-COLOR 1                                integer-5

                    BACKGROUND-COLOUR                     IS

                                        LEFT-JUSTIFY 1
```

```

```

Notes:

```cobol

```cobol

```cobol
    1 Syntax-checked only.
```

```

```

identifier-1

```cobol

```cobol

```cobol
     A data item whose value can be updated.

                                                                                    Procedure Division 271
              Identifier-1 can be an internal or external floating-point data item.
              Fields accepted or displayed require an attribute byte before and after the field. To accomplish this,
              space must be available on the screen for, at a minimum, the initial display attribute. For this reason,
              line 1 and column 1 cannot be used for data because that position is required for the first display
              attribute. The lowest position that can be used on the screen for data is line 1, column 2.
              For example:

              The AT phrase sets the starting line and column for the fields that will be accepted or displayed. It
              does not indicate the position of the initial display attribute.
              It is your responsibility to ensure that each field is positioned on the screen to prevent attribute bytes
              from overlaying data bytes, and to prevent data bytes from overlaying attribute bytes. You should
              also be aware that the ending attribute byte will be the normal attribute defined for the specific
              workstation. Therefore, you should ensure that the attributes are specified in the correct order to
              obtain the expected results.
              You should initially clear the screen by using a DISPLAY statement that contains the WITH BLANK
              SCREEN phrase.
              When identifier-1 does not fit within the screen, then alphanumeric data is truncated and numeric
              data is not put on the screen.
              If identifier-1 is a group item and there is no MODE IS BLOCK phrase, those elementary subordinate
              items that have names other than FILLER are displayed. They are displayed simultaneously and
              positioned on the screen in the order that their descriptions appear in the DATA DIVISION, separated
              by the lengths of the FILLER items in the group. For this purpose, the first position on a line is
              regarded as immediately following the last position on the previous line.
              When items are separated by FILLERs, the attribute bytes are included in the FILLER length, so a
              FILLER of one or two bytes would contain both the trailing and leading attributes of separate items. In
              the case of a one-byte FILLER, the trailing and leading attributes would occupy the same byte. Since
              data items are normally separated by one attribute byte, one-byte FILLER items are not necessary.
              REDEFINES, POINTER, PROCEDURE-POINTER, and INDEX-NAME data are ignored when found in the
              group item without the MODE IS BLOCK phrase.
```

```

```

The extended ACCEPT statement predisplays the value of identifier-1, accepting only the changed
value from the workstation after the ENTER key is pressed. Simply pressing the ENTER key does not
cause an update of the predisplayed data item.

The accepted value is the image of the characters taken from the screen positions designated to the
data item, and delimited by the cursor position at the time the FIELD EXIT key is pressed.

The FIELD EXIT key will convert all trailing spaces in the alphabetic and alphanumeric fields to
hexadecimal zeroes when the default compiler option *UNDSPCHR is in effect. For example:

DATA DIVISION.                 PIC AA VALUE 'A'.

```cobol

```cobol

```cobol
            01 STRUC1.         PIC 9(4) VALUE 123.
                       03 F11  PIC XXX VALUE 'B'.
                       03 F12
                       03 F13  AT 2102.
```

```

```

PROCEDURE DIVISION.

```cobol

```cobol

```cobol
            ACCEPT STRUC1
```

```

```

The ACCEPT statement in the example predisplays three fields:
 F11 starts at line 21, column 2. Its attribute byte occupies line 21, column 1.
 F12 starts at line 21, column 5. Its attribute byte occupies line 21, column 4.
 F13 starts at line 21, column 10. Its attribute byte occupies line 21, column 9.
Here is the visual result at line 21:

00000000011111111112
12345678901234567890

  A 123 B


```cobol

```cobol

```cobol
                Start of F13
      Start of F12
```

```

```

Start of F11

Note that numeric field F12 is right-justified, and its first position consists of a space.

When you place the cursor at the end of field F13 and press the FIELD EXIT key in response to the
values of the three fields, the values of the fields remain unchanged. Trailing spaces (X'40') in F11
and F13 do, however, become hexadecimal zeroes, so the test IF F13='B' will fail after the ACCEPT
operation.

To avoid trailing hexadecimal zeroes, use the SPACE-FILL phrase. If existing programs already include
extended ACCEPT statements without this phrase, and program changes are costly or not the desired
solution, you can consider using the *NOUNDSPCHR compiler option. Use this option exclusively
for programs in which the extended ACCEPT and extended DISPLAY statements handle displayable
characters only.

The displayable-only characters will be handled if:

 Extended DISPLAY statements do not use binary, internal floating-point, or packed data (directly or
  redefined).

 Extended ACCEPT statements do not use binary, internal floating-point, or packed data redefined as
  alphanumeric fields.

Note: The MODE IS BLOCK phrase is an implied redefinition of a data group to an alphanumeric field.

For example:

01  STRUC2.


```cobol

```cobol

```cobol
    03 F21 PIC 99.

    03 F22 PIC 9(10) USAGE COMP-3 VALUE 1111123.

    03 F23 PIC X(5).
```

```

```

ACCEPT STRUC2 MODE IS BLOCK AT 0102 will contain nondisplayable characters because it will be
handled as one alphanumeric field 13 bytes long.


```cobol

```cobol

```cobol
                                                    Procedure Division 273
     When the program runs on a workstation with a remote controller and with 5250 emulation, the
     ILE COBOL run time changes compiler option *UNDSPCHR, if it is in effect, to *NOUNDSDPCHR and
     sends an informational message to the user. When your system configuration encompasses a variety
     of workstation controllers, use of the *NOUNSDPCHR option is recommended to achieve consistency
     of results. To enforce this option effectively, specify NOUNDSPCHR on the PROCESS statement in the
     COBOL source program.
```

```

```

Considerations for Floating-Point Data Items

You should consider the following when using floating-point data items with the ACCEPT statement.

It is possible that when an external floating-point literal is ACCEPTed, slight inaccuracies can result. This
is especially true if the floating-point data item is moved after it is ACCEPTed. The floating-point data type
is an approximation, and when an external floating-point literal is moved, it is first converted to a true
floating-point value (IEEE), which can also affect its accuracy.

For example, consider the following ACCEPT:

  77 external-float-1 PIC +9(3).9(13)E+9(3).

```cobol

```cobol

```cobol
         ACCEPT external-float-1 FROM CRT.
         DISPLAY "EXTERNAL-FLOAT-1=" external-float-1.
```

```

```

The displayed result after +123455779012.3453E+297 is ACCEPTed is:

  EXTERNAL-FLOAT-1=+123.4557790123452E+306

Data Categories

The following table shows the data categories handled by the extended ACCEPT statement. These data
categories are also supported by the extended DISPLAY statement. (The extended ACCEPT and DISPLAY
statements do not support data items with scaling positions in the PICTURE clause.)

Table 31. Data Categories Handled by Extended ACCEPT

Category                    Initial Display           Entering Data  Data Item Updated

```cobol

```cobol

```cobol
                                                      D              B, C
```

```

```

Alphabetic                  A, B, C                   D, G, H        O

Numeric (internal, binary,  B, C, E, F, F1, F2        D, G, H        O
decimal or packed decimal)                            J, H           K, O

```cobol

```cobol

```cobol
                                                      D              B, C
```

```

```

Numeric (zoned decimal)     B, C, F, F1, F2           J              L

```cobol

```cobol

```cobol
                                                      D, M, N        B, C
```

```

```

Numeric-edited              A, I                      D              B, C

```cobol

```cobol

```cobol
                                                      D              B, C, L
```

```

```

Alphanumeric                A, B, C                   Q              O

```cobol

```cobol

```cobol
                                                      Q              O
```

```

```

Alphanumeric-edited         A, I

Boolean                     A, B, C

DBCS                        A, B, C

DBCS-edited                 A, B, C

Internal floating-point     A, I, I1, P

External floating-point     A, I, I1

A

```cobol

```cobol

```cobol
     Left justified (by default).
```

```

```

B

```cobol

```cobol

```cobol
     For RIGHT-JUSTIFY, trailing spaces and hexadecimal zeros are removed, and data is moved to the
     rightmost position.
```

```

```

C

```cobol

```cobol

```cobol
     For ZERO-FILL, trailing spaces and hexadecimal zeros are converted to zeros if data is left-justified.
     Leading spaces are converted to zeros if data is right-justified.

     If only SPACE-FILL is specified, trailing hexadecimal zeros are converted to spaces.
```

```

```

D

```cobol

```cobol

```cobol
     If RIGHT-JUSTIFY and ZERO-FILL (or SPACE-FILL) are specified, the workstation will right-justify and
     zero-fill or space-fill the field when the field exit key is pressed. ZERO-FILL does not work with DBCS.

     If only ZERO-FILL (or SPACE-FILL) is specified, the workstation does not make any conversions.
```

```

```

E

```cobol

```cobol

```cobol
     A binary or packed number is converted to zoned decimal before it is displayed.
```

```

```

F

```cobol

```cobol

```cobol
     The following conditions occur:

      The number is padded with spaces on the left before it is displayed.
      Initially, the decimal point is inserted for decimal digits, to divide the integer from the fractional

       digits.
      One position is reserved for the decimal point if there are fractional digits.
      If DECIMAL-POINT IS COMMA is specified in the SPECIAL-NAMES paragraph, then the meanings of

       comma and period are reversed. Note, there is no association with the system value QDECFMT.
      One position is reserved for the sign, if a number is signed.
      If the number has a negative sign, the sign is displayed. By default, the sign is leading.
```

```

```

F1

```cobol

```cobol

```cobol
     When ZERO-FILL is specified, leading zeros are displayed.
```

```

```

F2

```cobol

```cobol

```cobol
     When TRAILING-SIGN is specified, the sign occupies the rightmost position.
```

```

```

G

```cobol

```cobol

```cobol
     Digits, blanks, and the following symbols are accepted:

      - (minus)
      + (plus)
      . (period)
      , (comma)

     The sign must be entered in the leading or trailing position. The decimal point must be entered before
     the fractional digits. Digits are not justified. A comma separates each group of three integer digits.
```

```

```

H

```cobol

```cobol

```cobol
     A number has the following characteristics:

     1. The sign symbol value is optional and if present, may precede any digit value (a leading sign) or
         may follow the digit value (a trailing sign). Valid signs are positive and negative. The sign symbol,
         if it is a leading sign, may be preceded by blank characters. If the sign symbol is a trailing sign, it
         must be the rightmost character in the field. Only one sign symbol is allowed.

     2. Up to 31 decimal digits may be specified. Valid decimal digits are in the range 0 through 9. The first
         decimal digit may be preceded by blank characters but blank characters located to the right of the
         leftmost decimal digit are not valid.

         The decimal digits may be divided into two parts: an integer part and a fractional part. Digits to
         the left of the decimal point are interpreted as integer values. Digits to the right are interpreted
         as fractional values. If no decimal point symbol is included, the value is interpreted as an
         integer value. If the decimal point symbol precedes the leftmost decimal digit, the digit value
         is interpreted as a fractional value, and the leftmost decimal digit must be adjacent to the decimal
         point symbol. If the decimal point follows the rightmost decimal digit, the digit value is interpreted
         as an integer value, and the rightmost decimal digit must be adjacent to the decimal point.

                                                                                                               Procedure Division 275
                  Decimal digits in the integer portion may optionally have comma symbols separating groups of
                  three digits. The leftmost group may contain one, two, or three decimal digits, and each succeeding
                  group must be preceded by the comma symbol and contain three digits. The comma symbol must
                  be adjacent to a decimal digit on either side.

                  Decimal digits in the fractional portion may not be separated by commas and must be adjacent to
                  one another.

         I
              The number is edited according to the implicit or explicit PIC symbol. ZERO-FILL, SPACE-FILL, and
              RIGHT-JUSTIFY do not affect an edited or floating-point field.

         I1
              TRAILING-SIGN does not affect an edited or floating-point field.

         J
              Data should be entered with edited symbols.

         K
              All editing symbols are removed, then the resulting number is moved back with editing into the
              numeric-edited field. A run-time message will be issued if nonnumeric characters are detected.

         L
              Data is moved back into the field and no editing is performed. It is the user's responsibility to ensure
              that the edited format is followed.

         M
              Digits, blanks, and the following symbols are accepted:

               - (minus)
               + (plus)
               . (period)
               , (comma)

         N
              Any character that is not a zero or a one will generate an error message.

         O
              The numeric field is aligned on the assumed decimal position. See "Alignment Rules" on page 137 for
              the rules about positioning data.

         P
              An internal floating-point number is converted to external floating-point before it is displayed.

               A COMP-1 item will display as if it had an external floating-point PICTURE clause of -.9(8)E-99
               A COMP-2 item will display as if it had an external floating-point PICTURE clause of -.9(17)E-999

         Q
              Data must be entered following the rules for formation of a floating-point literal (see "Floating-Point
              Literals" on page 40). The exponent is optional.

         The phrases following identifier-1 can be in any order. All phrases specified apply to the previous
         identifier.

       AT Phrase

         The AT phrase indicates the absolute address on the screen at which the ACCEPT operation is to start. If
         the AT phrase is not specified, the ACCEPT operation starts at line 1, column 2. It does not indicate the
         starting position of the leading attribute.

         The LINE phrase specifies the line at which the screen item starts on the screen.

         The COLUMN phrase specifies the column at which the screen item starts on the screen.

         COL is an abbreviation for COLUMN.

         The LINE and COLUMN phrases can appear in any order.
```

```

```

identifier-2, integer-1

```cobol

```cobol

```cobol
     Identifier-2 and integer-1 must be an unsigned numeric integer with a value greater than or equal to
     zero and less than 9 digits. If the value for LINE or COLUMN is negative, the absolute value is taken.
     Identifier-2 or integer-1 is moved into a PIC 9(3) number.
     Identifier-2 cannot be an internal or external floating-point data item.
```

```

```

Certain combinations of line and column numbers have special meaning:
 Until the column comes within range, out of range column values are reduced by the line length and

  the line value is incremented. A column number may cause the line number to be incremented several
  times.
 Out of range line values cause the screen to scroll up one line. The effect is the same as if the line
  number of the bottom line had been specified. The screen is never scrolled more than one line up
  regardless of the line specified.
 If column and line numbers are both out of range, out of range columns are handled first followed by out
  of range lines (according to rules above).
 If the line and column numbers given are both zero, the ACCEPT starts at the position following that
  where the preceding ACCEPT operation finished. Column 1 of each line is considered to follow the last
  column of the previous line.
 If the line number is zero, but a non-zero column number is specified, the ACCEPT starts at the specified
  column, on the line following that where the preceding display operation finished.
 If the column number is zero, but a non-zero line number is specified, the ACCEPT starts on the
  specified line, at the column following that where the preceding display operation finished.
identifier-3, integer-2


```cobol

```cobol

```cobol
     Identifier-3 must be a PIC 9(4) or a PIC 9(6) field. Identifier-3 cannot be an internal or external
     floating-point data item.
     Integer-2 must be a 4- or 6-byte numeric field.
     If identifier-3 or integer-2 is 4 digits long, the first 2 digits specify the line, and the second 2 digits
     specify the column. If identifier-3 or integer-2 is 6 digits long, the first 3 digits specify the line, the
     second 3 digits specify the column.
```

```

```

FROM CRT Phrase

Indicates that the ACCEPT statement is extended.

MODE IS BLOCK Phrase

The identifier is to be treated as an elementary item; thus, even if it is a group item it is accepted as one
item.

ON EXCEPTION Phrases

If ON EXCEPTION is specified, imperative-statement-1 is executed if the ACCEPT operation finishes with
anything other than a normal completion. That is, if the CRT Status Key 1 is other than 0.
The use of the ON EXCEPTION phrase does not prevent the generation of a run-time message for such
conditions as workstation boundaries or out-of-screen ranges.
If NOT ON EXCEPTION is specified, imperative-statement-2 is executed if the ACCEPT operation finishes
with a normal completion.

END-ACCEPT Phrase

END-ACCEPT is optional. It is required if ACCEPT statements are nested.


```cobol

```cobol

```cobol
                                                                                                               Procedure Division 277
       WITH Phrase

         The WITH phrase allows the user to specify certain options for the ACCEPT operation. These options are
         described in the following phrases.

       AUTO (AUTO-SKIP) Phrase

         When a field has been filled by operator input, the cursor automatically steps to the next input field, rather
         than waiting for a terminating character to be entered. If the field is the last in a group, AUTO-SKIP acts as
         if the ENTER key had been pressed.
         AUTO and AUTO-SKIP may be used interchangeably.

       BELL (BEEP) Phrase

         An audible alarm sounds each time the item containing this phrase is accepted.
         BELL and BEEP may be used interchangeably.

       BLINK Phrase

         The screen item blinks when it appears on the screen.

       FULL (LENGTH-CHECK) Phrase

         The operator must either leave the screen item completely empty or fill it entirely with data. The FIELD-
         EXIT, FIELD+, FIELD- keys are not allowed. Any attempt to use the delete key on the data within the
         input field, followed by the enter key, is also not allowed. The FULL phrase can be satisfied by data that is
         initially displayed.
         If this phrase is specified at a group level, it applies to all suitable subordinate elementary items.
         The FULL phrase is effective during the execution of any ACCEPT statement.
         FULL and LENGTH-CHECK may be used interchangeably.

       HIGHLIGHT Phrase

         The screen item is in high-intensity mode when it appears on the screen.

       REQUIRED (EMPTY-CHECK) Phrase

         The REQUIRED phrase is used to ensure that a field does not remain empty.
         For alphanumeric items, this means that the field must contain at least one character other than a space
         or a hexadecimal zero. For numeric items, the field must contain a value of other than zero.
         If a field remains empty when this phrase is specified, a run-time message will be issued which requires
         the user to press the reset key and then to re-enter the data.
         REQUIRED and EMPTY-CHECK may be used interchangeably.

       REVERSE-VIDEO Phrase

         The screen item is displayed in reverse image.

       SECURE (NO-ECHO) Phrase

         Operator-keyed data is prevented from appearing on the screen. This phrase may be specified on a group
         screen item, in which case it applies to all suitable elementary items which are subordinate to that item.
         When the SECURE phrase is specified, only spaces and cursor appear in the screen item.
         SECURE and NO-ECHO may be used interchangeably.

       UNDERLINE Phrase

         The screen item is underlined when it appears on the screen.
```

```

```

RIGHT-JUSTIFY Phrase

Operator-keyed characters are moved on the screen to the rightmost character positions of the field.
Trailing spaces and trailing hexadecimal zeros are removed.

This option affects only non-edited data items. This takes effect upon display of the initial data in the data
item and also upon termination of the ACCEPT operation. This is the only way in which numeric data are
handled.

If the data item is defined with the JUSTIFIED RIGHT clause in the DATA DIVISION, then the data item is
treated as if the RIGHT-JUSTIFY phrase had been specified.

SIZE Phrase

Specifies the size of the data item on the screen. You can use this phrase with elementary data items only.

The SIZE phrase has no effect if the size you specify is zero. In this case, the length of the field is used to
display the data item.

If you specify a size that is less than the size implied by the associated PICTURE clause, only the leftmost
portion of the data item appears on the workstation display.

When the size specified for a numeric or numeric-edited data item is less than that implied by the
PICTURE clause, truncation of the rightmost positions occurs when the value is displayed, or predisplayed
in the ACCEPT operation. The data item is then updated following the rules for the MOVE operation.

If you specify a SIZE literal whose value causes the field length to exceed the screen size, alphanumeric
data will be truncated and numeric data will be ignored and not displayed.

For justified items, only the rightmost portion appears when you specify a size that is smaller than the
length of the item.

If the size you specify is greater than the size implied by the PICTURE clause, the displayed version of the
item is padded with spaces. The padding occurs on the right.

SPACE-FILL Phrase

For non-edited data items, trailing hexadecimal zeros are converted to spaces, and the items appear on
the screen with zero-suppression in all character positions. This takes effect when initial data in the data
item is displayed and again when the ACCEPT operation into the data item is terminated. This option has
no effect on edited fields.

TRAILING-SIGN Phrase

The operational sign appears in the rightmost character position of the field. This takes effect upon
display of initial data in the data item and also upon termination of the ACCEPT operation. This option
affects only signed, non-edited numeric data items. When this option is not specified, the sign precedes
the number.

UPDATE Phrase

The current contents of the data item are displayed before the operator is prompted to key in any new
data; the initial data is then treated as though it were operator-keyed.

Predisplaying by Data Type

In the absence of the UPDATE phrase, you can control the predisplaying of some data. To predisplay only
numeric-edited data, specify the *ACCUPDNE option of the EXTDSPOPT parameter. To predisplay all data,
use the default option, *ACCUPDALL.

ZERO-FILL Phrase

Non-edited data items appear on the screen with no zero-suppression. For left-justified data, trailing
spaces and trailing hexadecimal zeros are converted to zeros. For right-justified data, leading spaces are
converted to zeros.


```cobol

```cobol

```cobol
                                                                                                               Procedure Division 279
         This takes effect when initial data in the data item is displayed and again when the ACCEPT operation into
         the data item is terminated. It has no effect on edited fields.

       Phrases Syntax Checked Only

         The following phrases are syntax checked
         Syntax checked and then treated as documentation by the compiler.
          PROMPT CHARACTER

           - The PROMPT CHARACTER clause causes the empty character positions on the screen to be marked.
               identifier-5
                    Identifier-5 must be a single-character alphabetic or alphanumeric data item. Identifier-5 must
                    not be subject to an OCCURS clause.
               Literal-1
                    Literal-1 must be a 1-character nonnumeric literal or a figurative constant.

          FOREGROUND-COLOR or FOREGROUND-COLOUR
           - The FOREGROUND-COLOR/FOREGROUND-COLOUR clause specifies the foreground color of the
               screen item.
               integer-4
                    Integer-4 must be an unsigned numeric integer.

          BACKGROUND-COLOR or BACKGROUND-COLOUR
           - The BACKGROUND-COLOR/BACKGROUND-COLOUR clause specifies the background color of the
               screen item.
               integer-5
                    Integer-5 must be an unsigned numeric integer.

          LEFT-JUSTIFY

       Format 7 Considerations

         If identifier-1 is a group item and there is no MODE IS BLOCK phrase, those elementary subordinate items
         that have names other than FILLER are accepted. They are positioned on the screen in the order that their
         descriptions appear in the DATA DIVISION, and are separated by the lengths of the FILLER items in the
         group.
         For this purpose, the first position on a line is regarded as immediately following the last position on the
         previous line. The items are accepted in the same order.
         Unless otherwise specified in the CURSOR clause, the cursor initially points at the start of the first item.
         As the ACCEPT operation into each item terminates, the cursor moves to the start of the next item.
         The CURSOR clause has no effect on the position of the fields; it can only change the cursor position for
         the ACCEPT statement according to stated rules.
         Numeric items with PICTURE clauses containing the symbol P are not supported by the extended ACCEPT
         statement.
         Unless you specify MODE IS BLOCK, data items must not contain fixed-length tables. Data items must not
         contain variable-length tables whether or not you specify MODE IS BLOCK.

       Extended ACCEPT and Extended DISPLAY Considerations

         The following considerations are common to both the extended ACCEPT and the extended DISPLAY
         statements.

         Screen Format
         Extended ACCEPT and DISPLAY operations support a 24-line by 80-column screen format.
```

```

```

When extended ACCEPT or DISPLAY operations are processed, no other display file should be open by
the program. If TRANSACTION files are coded in a program that contains extended ACCEPT or DISPLAY
statements, it is the user's responsibility to ensure that TRANSACTION I/O does not interfere with
extended ACCEPT or DISPLAY statements. Conversely, the user should ensure that extended ACCEPT or
DISPLAY statements do not interfere with TRANSACTION I/O operations.

Subscripting and Reference Modification

Subscripted items, and reference modified items are both supported.

Performance

Unless you specify the EXTDSPOPT(*NODFRWRT) parameter (no deferred writing) in the CRTCBLMOD
or CRTBNDCBL command, the ILE COBOL compiler buffers all extended DISPLAY statements until the
next ACCEPT statement is encountered. While the *NODFRWRT option allows you to associate data
errors with the statements that cause them by performing DISPLAY statements as they are encountered,
the deferred writing (*DFRWRT) option improves performance by buffering data streams generated by
consecutive DISPLAY statements.

DBCS Processing

DBCS programs can run on a DBCS system only if they have been compiled on a DBCS system:

 The user must code shift-in and shift-out characters properly to permit the continuation of DBCS items.
  See the appendix on Double-Byte Character Set support in the IBM Rational Development Studio for i:
  ILE COBOL Programmer's Guide for the rules about continuing DBCS items.

 DBCS content is governed by the rules discussed in the appendix on Double-Byte Character Set support
  in the IBM Rational Development Studio for i: ILE COBOL Programmer's Guide.

 Unless the user specifies the *NOUNDSPCHAR (no undisplayable characters) option of the extended
  display parameter of the CRTCBLMOD or CRTBNDCBL command, or the equivalent process statement
  option, data is passed to the screen exactly as sent. If the *NOUNDSPCHAR option is specified, the data
  is examined by the workstation for the presence of control information. In that case, output data must
  contain only valid displayable characters.

 When the length of an alphabetic or an alphanumeric field is less than 4 bytes, an error is not generated
  if a value of less than hexadecimal 40 is encountered.

Combinations of Phrases

When one ACCEPT or DISPLAY statement contains the UNDERLINE, HIGHLIGHT and REVERSE-VIDEO
phrases in one WITH phrase, the HIGHLIGHT phrase is ignored. A warning message (LNC0265) is
generated at compilation time if this combination is coded. In an extended DISPLAY statement, the UPON
CRT-UNDER phrase is equivalent to the UNDERLINE phrase. To protect a field from being displayed on the
screen, use the SECURE option.

TRANSACTION Files

Using extended ACCEPT/DISPLAY statements and TRANSACTION files in the same program is
not recommended. If extended ACCEPT/DISPLAY statements are used in the same program as
TRANSACTION files, then the TRANSACTION file should be closed when the extended ACCEPT/DISPLAY
statements are performed. Unpredictable results will occur if an extended ACCEPT/DISPLAY statement
is performed when a TRANSACTION file is open. A severe error may be generated or data on the
workstation may be overlapped or intermixed.

Remote Workstations

Extended ACCEPT and extended DISPLAY statements do not run on remote workstations attached to
5251 Model 12 controllers.

The EXTDSPOPT(*NOUNDSPCHR) parameter in the CRTCBLMOD or CRTBNDCBL command allows you
to use extended ACCEPT and extended DISPLAY statements at remote workstations attached to 3174
and 3274 controllers, provided that your data does not contain undisplayable characters. The CLEAR and
HELP keys cannot be used to accept data when using remote controllers.


```cobol

```cobol

```cobol
                                                                                                               Procedure Division 281
```

```

```

Differences from COBOL/2* Processing

The ILE COBOL extended ACCEPT and DISPLAY statements are similar to the ACCEPT and DISPLAY
statements (Format 2). The exceptions are discussed in "Appendix I. ACCEPT/DISPLAY and COBOL/2
Considerations" on page 632.
> **End of IBM Extension**
> **IBM Extension**
Format 9 - Data Area

The ACCEPT statement retrieves information from the data area specified in the FOR phrase.

ACCEPT Statement - Format 9 - Data Area          identifier-2

```cobol

```cobol

```cobol
                                                   literal-1
     ACCEPT identifier-1 FROM mnemonic-name FOR

               LIBRARY  identifier-3             AT       identifier-4
```

```

```

IN                        literal-2

```cobol

```cobol

```cobol
                                                               integer-1
```

```

```

WITH LOCK                               EXCEPTION imperative-statement-1

```cobol

```cobol

```cobol
                        ON
```

```

```

NOT                     EXCEPTION imperative-statement-2       END-ACCEPT


```cobol

```cobol

```cobol
           ON
```

```

```

For more information and an example of how to use data areas, see the "Using Data Areas You Create"
information in the "Passing Data Using Data Areas" section of the IBM Rational Development Studio for i:
ILE COBOL Programmer's Guide.

identifier-1

Identifier-1 can be class alphanumeric, numeric, DBCS, or national.

If the description of identifier-1 contains a TYPE clause, the type-name referenced in that clause must be
elementary.

FROM Phrase

The FROM phrase specifies a mnemonic-name that must be associated with an environment name of
DATA-AREA in the SPECIAL NAMES paragraph.

FOR Phrase

Identifies the operating system data area to retrieve information from. If the specified data area cannot
be found at runtime, an ON EXCEPTION error occurs.

identifier-2

```cobol

```cobol

```cobol
     Must be an alphanumeric data item. The contents of identifier-2 must represent a valid operating
     system data area name. Operating system data area names are at most 10 characters long, thus the
     first 10 characters of identifier-2 are used to form the data area name.
```

```

```

literal-1

```cobol

```cobol

```cobol
     Must be nonnumeric and at most 10 characters long.
```

```

```

LIBRARY Phrase

Is used to specify the name of the operating system library in which the data area is to be found. The
special values *LIBL (search using the job's library list) or *CURLIB (search the current library) may be
specified. If the LIBRARY phrase is omitted, the job's library list is used to search for the data area.

identifier-3

```cobol

```cobol

```cobol
     Must be an alphanumeric data item. Since IBM i library names are at most ten characters long , only
     the first ten characters of identifier-3 are used to form the library name.
```

```

```

literal-2

```cobol

```cobol

```cobol
     Must be nonnumeric and at most 10 characters long.
```

```

```

Identifier-2, identifier-3, literal-1, and literal-2 are not affected by the *MONOPRC compiler option. They
can contain an operating system quoted name (for details, see "Rules for Specifying Names" in the CL


```cobol

```cobol

```cobol
                                                                          Procedure Division 283
```

```

```

and APIs section of the Programming category in the IBM i Information Center at this Web site - http://
www.ibm.com/systems/i/infocenter/).

AT Phrase

The AT phrase indicates the starting position in the data area from which text is received.

If the AT phrase is not specified, a starting position of 1 is assumed.

identifier-4, integer-1

```cobol

```cobol

```cobol
     Identifier-4 and integer-1 must be positive numeric integers with a value that ranges from 1 to the
     maximum data area size (2000).
```

```

```

WITH LOCK Phrase

While the ACCEPT statement is retrieving information into identifier-1, the data area is locked with an
LSRD (Lock Shared for Read) lock to prevent the data area from being changed. After identifier-1 is
accepted, the WITH LOCK phrase places a LEAR (Lock Exclusive Allow Read) lock on the data area. If a
lock cannot be placed on the data area, an exception condition occurs.

To maintain a lock on the data area after the transfer of data, specify this phrase. If a lock existed on
the data area prior to this statement and the statement did not contain a WITH LOCK phrase, the lock is
released.

(NOT) ON EXCEPTION Phrase

If an error occurs while accessing the data-area, then any imperative statement specified in the ON
EXCEPTION phrase is processed. In the absence of the ON EXCEPTION phrase, a run-time message
is issued. If the data area is accessed successfully, any imperative statement specified in the NOT ON
EXCEPTION phrase is processed.

END-ACCEPT Phrase

The END-ACCEPT explicit scope terminator serves to delimit the scope of the ACCEPT statement.
END-ACCEPT permits a conditional ACCEPT statement to be nested in another conditional statement.
END-ACCEPT may also be used with an imperative ACCEPT statement. For more information, see the
section on "Delimited Scope Statements" on page 252.
> **End of IBM Extension**
ADD Statement


```cobol

```cobol

```cobol
         The ADD statement adds two or more numeric operands and stores the result.

         ADD Statement - Format 1 - ADD
```

```

```

ADD       identifier-1  TO  identifier-2


```cobol

```cobol

```cobol
          literal-1                                     ROUNDED

                     SIZE ERROR imperative-statement-1
     ON

     NOT                SIZE ERROR imperative-statement-2        END-ADD

          ON
```

```

```

In Format 1, identifiers and literals preceding the keyword TO are added together, and this initial sum
is added to and stored in identifier-2. The initial sum is also added to each successive occurrence of
identifier-2, in the left-to-right order in which identifier-2 is specified.


```cobol

```cobol

```cobol
                                                                 Procedure Division 285
```

```

```

ADD Statement - Format 2 - ADD GIVING

ADD       identifier-1                       identifier-2  GIVING

```cobol

```cobol

```cobol
                                               literal-2
          literal-1                      TO

     identifier-3

                        ROUNDED

                     SIZE ERROR imperative-statement-1
     ON

     NOT                SIZE ERROR imperative-statement-2          END-ADD

                   ON
```

```

```

In Format 2, the values of the operands preceding the word GIVING are added together, and the sum is
stored as the new value of each data item referenced by identifier-3.

ADD Statement - Format 3 - ADD CORRESPONDING

ADD  CORRESPONDING      identifier-4 TO identifier-5


```cobol

```cobol

```cobol
          CORR                                             ROUNDED

                     SIZE ERROR imperative-statement-1
     ON

     NOT                SIZE ERROR imperative-statement-2          END-ADD

                   ON
```

```

```

In Format 3, elementary data items within identifier-4 are added to and stored in the corresponding
elementary items within identifier-5.

For all Formats:

identifier-1, identifier-2

```cobol

```cobol

```cobol
     Must be an elementary numeric item.
```

```

```

identifier-3

```cobol

```cobol

```cobol
     Must be an elementary numeric item or a numeric-edited item.
```

```

```

identifier-4, identifier-5

```cobol

```cobol

```cobol
     Must be a group item.
```

```

```

literal-1, literal-2

```cobol

```cobol

```cobol
     Must be a numeric literal.
```

```

```

In Format 1, the composite of operands is determined by using all of the operands in a given statement.

In Format 2, the composite of operands is determined by using all of the operands in a given statement
excluding the data items that follow the word GIVING.

In Format 3, the composite of operands is determined separately for each pair of corresponding data
items.

For more information on the composite of operands, see the "Size of Operands" on page 257.
> **IBM Extension**

```cobol

```cobol

```cobol
         Floating-point data items and literals can be used anywhere a numeric data item or literal can be
         specified.
```

```

```

> **End of IBM Extension**
> **End of IBM Extension**
```cobol

```cobol

```cobol
         Processing of the CALL statement passes control to the first nondeclarative instruction of the called
         subprogram. Control returns to the calling program at the instruction following the CALL statement. If
         the called subprogram has no procedure division or nondeclarative section in the Procedure Division, the
         called subprogram issues an implicit EXIT PROGRAM.
         Whenever program control is transferred by the CALL statement and the called program directly or
         indirectly executes its caller, a recursive call has been made. Programs defined with the RECURSIVE
         attribute can execute a CALL statement that directly or indirectly executes itself. ILE COBOL does not
         allow recursion in non-recursive programs. A run time error message will be generated if recursion is
         attempted for a non-recursive program. For more information on calling programs and the associated
         concepts and terminology, see the IBM Rational Development Studio for i: ILE COBOL Programmer's Guide.
         The RETURN-CODE special register can be used to pass return code information from a program to its
         caller. See "RETURN-CODE Special Register" on page 442 for further information.
         CALL statement processing passes control to the called subprogram. If a CALL statement has a linkage of
         program object and the CALL statement names a program that does not exist in the specified library at
         run time, an error message is issued. The ON EXCEPTION or OVERFLOW phrase can be used to specify an
         error handling procedure.
         A called subprogram is in its initial state the first time it is called within a run unit. It is also in its initial
         state the first time it is called after a CANCEL statement.
         A program is in its initial state each time it is called if it is an initial program (if its PROGRAM-ID paragraph
         contains the INITIAL clause). On all other entries into the called subprogram, the subprogram is in its
         last-used state, except in the case of the PERFORM statement control mechanisms; these are always set
         to their initial state.
         Whenever an implicit or explicit STOP RUN occurs, the Languages and Utilities return code is set to 0.
         Otherwise, it is set to 2. The RETURN-CODE register is copied to the user portion of the work control
         block. See the RTVJOBA and DSPJOB commands in the CL Programming book for more information about
         return codes.
         The user return code is set to 0 at the start of the processing of any COBOL program, and before a call is
         made to another program.

                                                                                                                        Procedure Division 291
```

```

```

CALL Statement - Format 1


```cobol

```cobol

```cobol
      CALL

                                                              identifier-1

                                                                                                      literal-1

           LINKAGE 1                                                        environment-name-1
                                                                                   PROGRAM
                                      TYPE        IS
                                            PROGRAM 1

                     LIBRARY 1              identifier-5

           IN                               literal-4

           USING     BY Phrase

           ON EXCEPTION Phrase        NOT ON EXCEPTION Phrase

                           OVERFLOW imperative statement-3                            END-CALL
           ON
```

```

```

BY Phrase


```cobol

```cobol

```cobol
                          REFERENCE                           ADDRESS OF 1              identifier-2
           BY                                                            file-name-1  1

                          CONTENT                                            identifier-2
           BY                               ADDRESS OF 1
                                             LENGTH OF 1

                                                          literal-2 1
                                                       file-name-1 1
```

```

```

ON EXCEPTION Phrase                   imperative statement-1


```cobol

```cobol

```cobol
                           EXCEPTION
           ON
```

```

```

NOT ON EXCEPTION Phrase

NOT                  EXCEPTION              imperative statement-2


```cobol

```cobol

```cobol
           ON
```

```

```

Notes:

```cobol

```cobol

```cobol
    1 IBM Extension
```

```

```

CALL Statement - Format 2


```cobol

```cobol

```cobol
      CALL

                                                            identifier-1

                                                                                                        literal-1

           LINKAGE 1                                                      environment-name-1
                                                                               PROCEDURE
                                                TYPE          IS
                                                      PROCEDURE 1

           USING  BY Phrase

           RETURNING 1                                INTO             ADDRESS OF     identifier-4
              GIVING 1                                                                        END-CALL

           ON EXCEPTION Phrase NOT ON EXCEPTION Phrase

                                 OVERFLOW imperative statement-3
                 ON
```

```

```

BY Phrase


```cobol

```cobol

```cobol
                                                                                      identifier-2

                          REFERENCE                         ADDRESS OF 1
           BY
                                                                       file-name-1 1

                                                                          OMITTED 1

                                       CONTENT                                        identifier-2
                       BY
                                                            ADDRESS OF 1
```

```

```

BY VALUE Phrase

```cobol

```cobol

```cobol
                                                            LENGTH OF 1

                                                                       literal-2 1

                                                                       file-name-1 1

                                                                       OMITTED 1

                                                      BY VALUE Phrase

                                                                                                    Procedure Division 293
                          VALUE 1                                    identifier-3
           BY
                                              ADDRESS OF
```

```

```

SIZE IS Phrase                                 LENGTH OF


```cobol

```cobol

```cobol
                                                         literal-3

                                              float-literal-1        SIZE IS Phrase

                                              integer-1
```

```

```

SIZE                               integer-2


```cobol

```cobol

```cobol
          IS
```

```

```

ON EXCEPTION Phrase


```cobol

```cobol

```cobol
                EXCEPTION imperative statement-1
```

```

```

ON

NOT ON EXCEPTION Phrase

NOT                                EXCEPTION imperative statement-2


```cobol

```cobol

```cobol
      ON
```

```

```

Notes:

```cobol

```cobol

```cobol
    1 IBM Extension
```

```

```

identifier-1

```cobol

```cobol

```cobol
     Must be an alphanumeric or a procedure-pointer data item.
```

```

```

For an alphanumeric data item, the following rules apply:

 If the linkage is to a program object, the contents of identifier-1 must conform to the rules
  for formation of a program-name. The first 10 characters of identifier-1 are used to make the
  correspondence between the calling and the called program.

 If the linkage is to a procedure, the first 256 characters of identifier-1 are used. The called
  procedure must be in the same compilation unit as the calling procedure.

 Depending on the compiler option *MONOPRC, the contents of identifier-1 might need to be
  uppercase and conform to the rules for formation of program-names.

Procedure-pointer data items must be set to the address of a program or a procedure using the SET
statement prior to the CALL. For information on setting procedure-pointer data items, see "Format 6 -
Procedure-Pointer Data Item" on page 422.

literal-1

```cobol

```cobol

```cobol
     The CALL linkage determines the type of program called and thus also restricts the content and size
     of literal-1. The linkage made is either to a program object or an ILE procedure. If the linkage is
     to a program object, then literal-1 must be nonnumeric, uppercase (except for an extended system
     name), and must conform to the rules for formation of program-names. The first 10 characters of the
     literal are used to make the correspondence between the calling program and the called subprogram.
     Literal-1 can contain an extended name.
```

```

```

If the linkage is to an ILE procedure, then literal-1 must be nonnumeric and at most 256 characters
long. Depending on the compiler option *MONOPRC, literal-1 might need to be uppercase and
conform to the rules for formation of program-names. The literal must specify the program-name
of the called subprogram.
> **IBM Extension**
LINKAGE TYPE Phrase

The LINKAGE TYPE phrase is used to specify the type of linkage to be made on the CALL to literal-1.
environment-name-1


```cobol

```cobol

```cobol
     The type of linkage the compiler will generate for the CALL. Environment-name-1 can be defined as:
     PGM

          Linkage to a program object (*PGM) is generated.
     PRC

          Linkage to an ILE procedure is generated.
```

```

```

PROGRAM


```cobol

```cobol

```cobol
     Linkage to a program object (*PGM)
```

```

```

PROCEDURE


```cobol

```cobol

```cobol
     Linkage to an ILE procedure
```

```

```

If the LINKAGE TYPE phrase is not specified on the CALL statement, the linkage generated for the CALL
can be changed by specifying one of: the LINKAGE TYPE clause of the SPECIAL-NAMES paragraph, or the
LINKLIT parameter of the CRTCBLMOD or CRTBNDCBL command.
> **End of IBM Extension**
USING Phrase

Included in the CALL statement when parameters need to be passed to the called subprogram. If the
called subprogram is written in COBOL, it must contain a USING phrase in its Procedure Division header.
The number of operands in both USING phrases must be identical. For CALL statements with a LINKAGE
TYPE of program the maximum number of operands is 255, and for LINKAGE TYPE of procedure the
maximum number of operands is 16,382.

The sequence of identifiers in the USING phrase of the CALL statement and in the corresponding USING
phrase in the called subprogram's Procedure Division header determines the correspondence between
the identifiers used by the calling and called programs. This correspondence is by position, rather than by
name. For more information about the USING phrase, see "The USING Phrase" on page 227.

The attributes of the data passed depend on the requirements of the called subprogram. If a called
program requires several parameters, you must specify the identity of each parameter, rather than a
group item that consists of the parameters.


```cobol

```cobol

```cobol
                                                                                                               Procedure Division 295
```

```

```

> **IBM Extension**
Some procedures (for example, the ILE CEEDATE and CEEDAYS APIs) require that the operational
descriptor of one or more parameters is made available. This requirement must be satisfied by including,
in the SPECIAL-NAMES paragraph, a LINKAGE TYPE clause for the procedure with a USING phrase that
specifies the appropriate parameter. In addition, any such parameter must be defined as an elementary
data item with a USAGE of DISPLAY or DISPLAY-1, and it may not be reference modified.
> **End of IBM Extension**
> **IBM Extension**
ADDRESS OF special register

```cobol

```cobol

```cobol
     For information about this special register, see page "ADDRESS OF Special Register" on page 132.
     Note that the calculated ADDRESS OF is not allowed in this case.
```

```

```

file-name-1

```cobol

```cobol

```cobol
     Must appear in an FD entry. It passes a null pointer data item.
```

```

```

OMITTED

```cobol

```cobol

```cobol
     For standard parameters when a parameter is passed BY REFERENCE, a pointer to the original data
     item is passed to the called program. When OMITTED is specified, a NULL pointer is passed to the
     called program. In this case, the called program will use its default value.

     OMITTED can only be specified on calls to programs with a LINKAGE TYPE of procedure.
```

```

```

> **End of IBM Extension**
> **IBM Extension**
ADDRESS OF special register

```cobol

```cobol

```cobol
     For information about this special register, see page "ADDRESS OF Special Register" on page 132.
```

```

```

ADDRESS OF a data item

```cobol

```cobol

```cobol
     For information about this, see page "ADDRESS OF" on page 132.
```

```

```

LENGTH OF special register

```cobol

```cobol

```cobol
     The LENGTH OF special register contains the number of bytes used by a data item referenced by an
     identifier. For more information, see "LENGTH OF Special Register" on page 299.
```

```

```

literal-2

```cobol

```cobol

```cobol
     Can be:

      A nonnumeric literal

                                                                                                               Procedure Division 297
               A figurative constant
               A Boolean literal
               A DBCS literal
               National literal.

         file-name-1
              Must appear in an FD entry. It passes a pointer data item.

         OMITTED
              For standard parameters when a parameter is passed BY CONTENT, a pointer to a copy of the data
              item is passed to the called program. When OMITTED is specified, a NULL pointer is passed to the
              called program. In this case, the called program will use its default value.

              OMITTED can only be specified on calls to programs with a LINKAGE TYPE of procedure.
```

```

```

> **End of IBM Extension**
> **IBM Extension**
LENGTH OF Special Register

The LENGTH OF phrase creates an implicit special register whose contents equal the current length, in
bytes, of the data item referenced by the identifier.
The LENGTH OF special register has the implicit definition:

  USAGE IS BINARY, PICTURE 9(9)

You can use it anywhere in the Procedure Division where you can use a numeric data item having the
same definition as the implied definition of the LENGTH OF special register.
It can appear in the starting position or length expression of a reference modifier. However, the LENGTH
OF special register cannot be applied to any operand that is reference modified.

The LENGTH OF operand may not be a function, but the LENGTH OF special register will be allowed in a
function where an integer parameter is allowed.
If the LENGTH OF special register is used as the argument to the LENGTH function, the result will always
be 4, independent of the argument specified for LENGTH OF.
It cannot be either of the following:
 A receiving data item
 A subscript
You can use LENGTH OF in the BY CONTENT phrase of the CALL statement.
A date-time data item can be used in expressions using the LENGTH OF special register. The identifier
may also be a type-name, or an item that is subordinate to a type-name.
For a table element, the LENGTH OF special register contains the length, in bytes, of one occurrence. To
refer to a table element in this case, you do not need to use a subscript.
For a variable-length element, the LENGTH OF special register contains the length based on the current
contents of the occurs depending on (ODO) variable.
The register returns a value for any identifier whose length can be determined, even if the area referenced
by the identifier is currently not available to the program. For example, an identifier that is part of a
01-level record in a File Definition is not available until the corresponding file is open; however, the
LENGTH OF such an identifier can be determined before the file is open.


```cobol

```cobol

```cobol
                                                                                                               Procedure Division 299
         If, for a variable-length item, the contents of the ODO variable are not available, the LENGTH OF special
         register is undefined. For example, if an ODO variable is defined in the 01-level record of a file that is not
         open, no LENGTH OF value exists, and an error results.

         A separate LENGTH OF special register exists for each identifier referenced with the LENGTH OF phrase.

         For example:

             MOVE LENGTH OF A TO B
             DISPLAY LENGTH OF A, A
             ADD LENGTH OF A TO B
             CALL "PROGX" USING BY REFERENCE A BY CONTENT LENGTH OF A

         Note: The number of bytes occupied by a COBOL item is also accessible through the intrinsic function
         LENGTH (see "LENGTH" on page 510). LENGTH supports nonnumeric literals in addition to data names.
```

```

```

> **End of IBM Extension**
```cobol

```cobol

```cobol
      ON EXCEPTION Phrase

         This phrase handles the exceptions that result from program existence, program activation, authority, and
         storage if the original receiver of the exception is the caller. At that time, one of the following occurs:

         1. If the ON EXCEPTION phrase appears in the CALL statement, control transfers to imperative-
             statement-1. Processing then continues according to the rules for each statement specified in
             imperative-statement-1.

             If a procedure-branching or conditional statement causing explicit transfer of control runs, control
             transfers according to the rules for that statement. Otherwise, once imperative-statement-1 has run,

    control transfers to the end of the CALL statement, and the NOT ON EXCEPTION phrase, if specified, is
    ignored.
```

```

```

2. If the ON EXCEPTION phrase does not appear in the CALL statement, the NOT ON EXCEPTION phrase,

```cobol

```cobol

```cobol
    if specified, is ignored.
```

```

```

NOT ON EXCEPTION Phrase

If an exception condition does not occur (in other words, the called subprogram can be made available),
control transfers to the called program. After control returns from the called program, the ON EXCEPTION
phrase, if specified, is ignored, and control transfers to the end of the CALL statement (or to imperative-
statement-2, if the NOT ON EXCEPTION phrase is specified).
If control transfers to imperative-statement-2, processing continues according to the rules for each
statement specified in imperative-statement-2.
If a procedure-branching or conditional statement causing explicit transfer of control runs, control
transfers according to the rules for that statement. Otherwise, once imperative-statement-2 has run,
control transfers to the end of the CALL statement.
If you specify this phrase in conjunction with the ON OVERFLOW phrase, an error will result.

ON OVERFLOW Phrase

The ON OVERFLOW phrase has the same effect as the ON EXCEPTION phrase.

END-CALL Phrase

This phrase delimits the scope of the CALL statement. END-CALL permits a conditional CALL statement
to be nested in another conditional statement. END-CALL can also be used with an imperative CALL
statement.
For more information, see "Delimited Scope Statements" on page 252.

CALL Statement Considerations

Call identifier

You can use CALL identifier (where identifier is not a procedure-pointer) to call a nested ILE COBOL
program or a program object. The contents of the identifier determine, at run time, whether a nested
program is called or a program object is called.
An open pointer that associates an identifier with an object is set the first time you use the identifier in a
CALL statement.
If you carry out a call by an identifier to a program object that you subsequently delete or rename, you
must use the CANCEL statement to null the open pointer associated with the identifier. This ensures that
when you next use the identifier to call your program object, the associated open pointer will be set again.
The value of the open pointer changes if you change the value of the identifier and perform a call using
this new value.

CALL procedure-pointer

You can perform a static procedure call or a dynamic program call using the CALL procedure-pointer
statement.
Before using the CALL procedure-pointer statement, you must use the Format 6 SET Statement to set
the value of the procedure-pointer data item. To set the procedure-pointer data item to an ILE procedure,
specify LINKAGE TYPE IS PROCEDURE in the SET statement. To set the procedure-pointer data item to a
program object, specify LINKAGE TYPE IS PROGRAM.


```cobol

```cobol

```cobol
                                                                                                               Procedure Division 301
```

```

```

You can also use the LINKAGE TYPE clause of the SPECIAL-NAMES paragraph or the LINKLIT parameter
of the CRTCBLMOD or CRTBNDCBL command to determine which type of object the procedure-pointer
data item is set to. Refer to "LINKAGE TYPE Clause" on page 96 for information on using the LINKAGE
TYPE clause or the IBM Rational Development Studio for i: ILE COBOL Programmer's Guidefor information
on using LINKLIT parameter.

Length of Parameters

If the length of any parameter (in bytes), as defined in the calling program, does not match the length
expected by the called program, unexpected results could occur in the called or calling program. See the
section on "Passing and Sharing Data between Programs" in the IBM Rational Development Studio for i:
ILE COBOL Programmer's Guidefor details.

Program Termination Statements

The STOP RUN, EXIT PROGRAM, and GOBACK statements are used to return control from a called ILE
COBOL program. The action taken for each program termination statement when an error occurs, or a
program ends depends on whether control is returned from a main program or a subprogram. For details
on the behavior of the EXIT PROGRAM, STOP RUN, and GOBACK statements under various conditions,
see the section "Returning from an ILE COBOL Program" in the IBM Rational Development Studio for i: ILE
COBOL Programmer's Guide . For details on each individual program termination statement, see:

 "Format 2 (program)" on page 334
 "GOBACK Statement" on page 336
 "STOP Statement" on page 440
> **IBM Extension**
IBM i Graphics Support

You can use the CALL statement to access the following IBM i graphics routines:

 Graphical Data Display Manager (GDDM), a set of graphics primitives for drawing pictures
 Presentation Graphics Routines (PGR), a set of business charting routines.

You access all these graphics routines with the same format of the CALL statement:

CALL GDDM Statement - Format

CALL "GDDM" USING 1 routine-name


```cobol

```cobol

```cobol
                                                    data-name-1
```

```

```

Notes:

```cobol

```cobol

```cobol
    1 IBM Extension
```

```

```

Routine-name is the name of the graphics routine you want to use.

The data-names that follow routine-name are the parameters necessary to use certain graphics routines.
The number of parameters that you must specify varies, depending on which routine you select. When
you select a graphics routine, make sure each parameter is the correct size and data type as required by
that routine.

The following are examples of calling graphics routines. Remember, you must use the CALL literal format
and define each parameter as required by the graphics routine you use.

MOVE    "FSINIT" TO OS-400-GRAPHICS-ROUTINE-NAME.
CALL    "GDDM" USING OS-400-GRAPHICS-ROUTINE-NAME.


```cobol

```cobol

```cobol
     .  "GSFLD" TO OS-400-GRAPHICS-ROUTINE-NAME.
     .  "GDDM" USING OS-400-GRAPHICS-ROUTINE-NAME,
```

```

```

MOVE
CALL


```cobol

```cobol

```cobol
                                                                PIC-ROW, PIC-COL,
                                                                PIC-DEPTH, PIC-WIDTH.

         For more information about graphics routines and their parameters, see the GDDM Programming Guide
         book and the GDDM Reference.
```

```

```

> **End of IBM Extension**
```cobol

```cobol

```cobol
      LINKAGE TYPE Phrase
```

```

```

> **IBM Extension**

```cobol

```cobol

```cobol
         The LINKAGE TYPE phrase is used to specify the type of program that the CANCEL statement targets. It
         could target a program object (*PGM) or an ILE procedure.
         environment-name-1

              The type of program that the CANCEL statement will affect. Environment-name-1 can be defined as:
              PGM

                   A program object (*PGM)
              PRC

                   An ILE procedure
         PROGRAM

              A program object (*PGM) is canceled.
         PROCEDURE

              An ILE procedure is canceled.

         If the LINKAGE TYPE phrase is not specified on the CANCEL statement, the type of program canceled
         can be changed by specifying one of: the LINKAGE TYPE clause of the SPECIAL-NAMES paragraph, or the
         LINKLIT parameter of the CRTCBLMOD or CRTBNDCBL command.
```

```

```

> **End of IBM Extension**
> **IBM Extension**
COMMIT Statement


```cobol

```cobol

```cobol
         The COMMIT statement provides a way of synchronizing changes to data base records while preventing
         other jobs from modifying those records until the COMMIT is performed. The format of the COMMIT
         statement is:

                                                                                                                        Procedure Division 307
         COMMIT Statement - Format

                COMMIT

         When the COMMIT statement is executed, all changes made to files under commitment control, for
         the current commitment definition since the previous commitment boundary, are made permanent. A
         commitment boundary is established by the successful execution of a ROLLBACK or COMMIT statement.
         If no COMMIT or ROLLBACK has been issued in the current job, a commitment boundary is established
         by the first OPEN of any file under commitment control in the job. Changes are made to all files under
         commitment control, not just to files under commitment control in the COBOL program that issues the
         COMMIT statement.

         When a COMMIT is executed, all record locks held by the current commitment definition since the
         last commitment boundary for files under commitment control are released and the records become
         available. Commitment control can be scoped at the job level or the activation group level. Commitment
         control scopes to the activation group by default. This is important when your application involves non-
         ILE COBOL programs that run in a different activation group, such as a CL program.

         The COMMIT statement only affects files under commitment control. If a COMMIT is executed and there
         are no files opened under commitment control, the COMMIT statement has no effect and no commitment
         boundary is established.

         The COMMIT statement does not:

          Modify the I-O-FEEDBACK area for any file
          Change the file position indicator for any file
          Set a file status value for any file.

         For more information on commitment control, see the IBM Rational Development Studio for i: ILE COBOL
         Programmer's Guide.
```

```

```

> **End of IBM Extension**
```cobol

```cobol

```cobol
         arithmetic-expression
              Can be any arithmetic expression, as defined in "Arithmetic Expressions" on page 231.
              When the COMPUTE statement is executed, the value of the arithmetic expression is calculated, and
              this value is stored as the new value of each data item referenced by identifier-1.
              An arithmetic expression consisting of a single identifier, numeric function, or numeric literal allows
              the user to set the value of the data item(s) referenced by identifier-1 equal to the value of that
              identifier or literal.

      ROUNDED Phrase

         See "ROUNDED Phrase" on page 255.

      SIZE ERROR Phrases

         See "SIZE ERROR Phrases" on page 256.

      END-COMPUTE Phrase

         This explicit scope terminator serves to delimit the scope of the COMPUTE statement. END-COMPUTE
         permits a conditional COMPUTE statement to be nested in another conditional statement. END-COMPUTE
         may also be used with an imperative COMPUTE statement.
         For more information, see "Delimited Scope Statements" on page 252.
```

```

```

CONTINUE Statement


```cobol

```cobol

```cobol
         The CONTINUE statement allows you to specify a no operation statement. CONTINUE indicates that no
         executable instruction is present.
         CONTINUE Statement - Format

                CONTINUE

         The CONTINUE statement can be used anywhere a conditional statement or an imperative statement can
         be used. It has no effect on the execution of the program.
```

```

```

DELETE Statement


```cobol

```cobol

```cobol
         The DELETE statement removes a record from an indexed or relative file. For indexed files, the key may
         then be reused for record addition. For relative files, the space is then available for a new record with the
         same RELATIVE KEY value.
         When the DELETE statement is executed, the associated file must be open in I-O mode.

                                                                                                                        Procedure Division 309
```

```

```

DELETE Statement - Format


```cobol

```cobol

```cobol
     DELETE file-name
                                                RECORD
```

```

```

FORMAT 1                                                identifier-1

```cobol

```cobol

```cobol
                          IS                              literal-1
```

```

```

NULL-KEY-MAP 1                                          identifier-2

```cobol

```cobol

```cobol
                                    IS
```

```

```

INVALID                                                 imperative-statement-1


```cobol

```cobol

```cobol
                     KEY
```

```

```

NOT INVALID                                    imperative-statement-2           END-DELETE

```cobol

```cobol

```cobol
                              KEY
```

```

```

Notes:

```cobol

```cobol

```cobol
    1 IBM Extension
```

```

```

file-name

```cobol

```cobol

```cobol
     Must be defined in an FD entry in the Data Division and must be the name of an indexed or relative file.
```

```

```

After successful execution of a DELETE statement, the record is logically removed from the file and can no
longer be accessed. Execution of the DELETE statement does not affect the contents of the record area
associated with the file-name (or the content of the data item referenced by the data-name specified in
the DEPENDING ON phrase of the RECORD clause associated with file-name).

If the FILE STATUS clause is specified in the File-Control entry, the associated status key is updated when
the DELETE statement is executed.

The file position indicator is not affected by the processing of the DELETE statement.
> **IBM Extension**
DELETE Statement Considerations

The action of this statement can be inhibited at program run time by the inhibit write (INHWRT)
parameter of the Override with Database File (OVRDBF) CL command. When this parameter is specified,
non-zero file status codes are not set for data dependent errors. Duplicate key and data conversion
errors are examples of data dependent errors. For more information on the OVRDBF command, see the
CL and APIs section of the Programming category in the IBM i Information Center at this Web site -
http://www.ibm.com/systems/i/infocenter/.
> **End of IBM Extension**
```cobol

```cobol

```cobol
       See the IBM Rational Development Studio for i: ILE COBOL Programmer's Guide for information about file
       and record locking.
      For a file in sequential access mode, the INVALID KEY and NOT INVALID KEY phrases must not be
       specified; however, an EXCEPTION/ERROR procedure may be specified.

       For information about error handling, see "Common Processing Facilities" on page 259.

    Random or Dynamic Access Mode

     In random and dynamic access modes, the results of using the DELETE statement depend on the file
     organization.

     When it is a relative file, the system logically removes the record identified by the contents of the
     RELATIVE KEY data item. The space is then available for a new record with the same RELATIVE KEY value.
     If the file does not contain such a record, an INVALID KEY condition exists.

     On an indexed file, the system logically removes the record identified by the contents of the RECORD KEY
     data item. If the file does not contain such a record, an INVALID KEY condition exists.
```

```

```

> **IBM Extension**

```cobol

```cobol

```cobol
     When EXTERNALLY-DESCRIBED-KEY is specified for the file, the key fields in the record area2 for the
     format specified by the FORMAT phrase are used to find the record to be deleted. If the FORMAT phrase is
     not specified, the first format defined in the program for the file is used to find the record to be deleted.
```

```

```

> **End of IBM Extension**
> **IBM Extension**

```cobol

```cobol

```cobol
      FORMAT Phrase

         The FORMAT phrase applies only to indexed files of device type DATABASE. It is required when processing
         a file that has multiple record formats and has unique keys. If the record key is defined with duplicates,
         the FORMAT phrase is incorrect and is ignored.
         The value specified in the FORMAT phrase contains the name of the record format to use for this I-O
         operation. The system uses this to specify or select which record format must be operated on.
         If an identifier is specified, it must be a character string of ten characters or less, and it must be the name
         of one of the following:
          A Working-Storage Section entry
          A Linkage Section entry
          A record description entry for a previously opened file.
         If a literal is specified, it must be an uppercase character string of ten characters or less. A value of all
         blanks is treated as though the FORMAT phrase were not specified. If the value is not valid for a file, a
         FILE STATUS of 9K is returned and a USE procedure is invoked, if applicable for the file.
```

```

```

> **End of IBM Extension**
```cobol

```cobol

```cobol
      INVALID KEY Phrase

         The INVALID KEY phrase must be specified for files for which an applicable USE procedure is not
         specified. For more information, refer to "INVALID KEY Condition" on page 260.

      NOT INVALID KEY Phrase

         After the successful processing of a DELETE statement for which there is a NOT INVALID KEY phrase,
         control transfers to the imperative statement associated with the phrase.

      END-DELETE Phrase

         This explicit scope terminator delimits the scope of the DELETE statement. It permits a conditional
         DELETE statement to be nested in another conditional statement. END-DELETE can also be used with an
         imperative DELETE statement.
```

```

```

DISPLAY Statement


```cobol

```cobol

```cobol
         The DISPLAY statement transfers the contents of each operand to the output device. The contents are
         displayed on the output device in the order, left to right, in which the operands are listed.
```

```

```

> **IBM Extension**

```cobol

```cobol

```cobol
          Format 2 - Local Data Area
          Format 3 - Workstation I/O
          Format 4 - Session I/O
          Format 5 - Data Area
```

```

```

> **End of IBM Extension**
If it is numeric and is not described as external decimal, the identifier is converted automatically to
external format, as follows:

 Binary or internal decimal items are converted to external decimal. Negative signed values cause a
  low-order sign to be displayed. For example, if SIGN with SEPARATE CHARACTER is not specified
  and two numeric items have the values -34 and 34, they are displayed as 3M and 34, respectively.
  If SIGN with SEPARATE CHARACTER is specified, a + or a - sign is displayed as either leading or
  trailing, depending on how the number was specified.

  Note: Group items containing packed, binary, floating-point, or date-time data (COMP, COMP-1,
  COMP-2, COMP-3, PACKED-DECIMAL, BINARY, COMP-4, or COMP-5) should not be displayed
  on a display station. Such data can contain display station control characters which can cause
  undesirable and unpredictable results.
> **IBM Extension**
 Can be an internal or external floating-point data item. Internal floating-point numbers are

  converted to external floating-point numbers for display, such that:

  - A COMP-1 item will display as if it had an external floating-point PICTURE clause of -.9(8)E-99


```cobol

```cobol

```cobol
                                                                                         Procedure Division 313
                - A COMP-2 item will display as if it had an external floating-point PICTURE clause of -.9(17)E-999
                It is possible that when an external floating-point literal is displayed, slight inaccuracies can result.
                This is especially true if the DISPLAY takes place after a MOVE. The floating-point data type is an
                approximation, and when an external floating-point literal is moved, it is first converted to a true
                floating-point value (IEEE), which can also affect its accuracy.
                For example, consider the following DISPLAY:

                       77 external-float-1 PIC +9(3).9(13)E+9(3).
                              MOVE +123455779012.3453E+297 to external-float-1.
                              DISPLAY "EXTERNAL-FLOAT-1=" external-float-1.

                The displayed result after the MOVE is:

                       EXTERNAL-FLOAT-1=+123.4557790123452E+306
```

```

```

> **End of IBM Extension**
```cobol

```cobol

```cobol
         literal-1

              May be any figurative constant. When a figurative constant is specified, only a single occurrence of
              that figurative constant is displayed.
              Each numeric literal must be an unsigned integer.
```

```

```

> **IBM Extension**

```cobol

```cobol

```cobol
              Floating-point literals are allowed.
```

```

```

> **End of IBM Extension**
> **IBM Extension**

```cobol

```cobol

```cobol
              DBCS and national literals are allowed. The ALL figurative constant can be used with DBCS and
              national literals in a DISPLAY verb.
```

```

```

> **End of IBM Extension**
```cobol

```cobol

```cobol
              When the UPON phrase is omitted, the DISPLAY statement sends output to the REQUESTOR.
         WITH NO ADVANCING

              This phrase is syntax checked only and ignored. For a description of a functional WITH NO
              ADVANCING phrase see "Format 4 - Session I/O" on page 322.
```

```

```

DISPLAY Statement Behavior

The DISPLAY statement transfers the data in the sending field to the output device. The size of the
sending field is the total character count of all operands listed. If the hardware device is capable of
receiving data of the same size as the data item being transferred, then the data item is transferred. If the
hardware device is not capable of receiving data of the same size as the data item being transferred, then
one of the following applies:

 If the total character count is less than the device maximum logical record size, the remaining rightmost
  characters are padded with spaces.

 If the total character count exceeds the maximum, as many records are written as are needed to display
  all operands. Any operand being printed or displayed when the end of a record is reached is continued
  in the next record.
> **IBM Extension**
 If a DBCS or national operand must be split across multiple records, it splits only on a double-byte
  boundary.
> **End of IBM Extension**
When a program in a batch job processes a DISPLAY statement without the UPON phrase, or with an
UPON phrase associated with the REQUESTOR, the output is sent to the job log in an informational
message of severity 99. You can change the severity of this message using the Change Message
Description (CHGMSGD) CL command. For more information, see theCL and APIs section of the
Programming category in the IBM i Information Center at this Web site - http://www.ibm.com/systems/i/
infocenter/

For an interactive job that uses display device files, DISPLAY statements are not normally used. If you do
use them, the following considerations apply.

When an interactive job processes a DISPLAY statement, the logical record appears on the screen in the
Program Messages display.

The following screen shows a sample Program Messages display.


```cobol

```cobol

```cobol
                                               Display Program Messages
```

```

```

JOB 000745/QPGMR/WS1 started on 02/17/92 at 14:50:22 in subsystem QINTER 1
SAMPLE PROGRAM MESSAGE FROM PREVIOUS CALL OF PROGRAM. 2
SAMPLE PROGRAM MESSAGE FROM CURRENT CALL OF PROGRAM. 2

 1 System messages for this session.


```cobol

```cobol

```cobol
                                                                            Procedure Division 315
```

```

```

 2 Program messages for this session.

This display contains messages from the current program processing, as well as messages relating to
other activities in the session.

When a DISPLAY statement is processed, the characteristics of the display device file on the screen
determine whether or not to suspend program processing:

 RSTDSP(*NO)

  If you specify this parameter when you change or create the display device file, DISPLAY statement
  processing suspends program processing, and the Program Messages display appears on the screen.
  Press Enter to resume program processing and immediately return the previous display to the screen.
 RSTDSP(*YES)

  If you specify this parameter when you change or create the display device file, or run the DISPLAY
  statement from the Command Entry display, DISPLAY statement processing does not suspend program
  processing.

  The Program Messages display appears on the screen and remains there until either:

  - The program processes a nonsubfile READ or WRITE statement for the file. The Program Messages

```cobol

```cobol

```cobol
      display then disappears, and the previous display returns to the screen.
```

```

```

  - The program ends.

  Note: If you want to suspend program processing, code an ACCEPT statement after the DISPLAY
  statement. This suspends program processing until you press Enter.

To view output records after the program terminates, press the F10 key from the Command Entry display.

For additional information on interactive processing, see the IBM Rational Development Studio for i: ILE
COBOL Programmer's Guide . For additional information on the RSTDSP parameter, see the CHGDSPF and
CRTDSPF commands in the CL and APIs section of the Programming category in the IBM i Information
Center at this Web site - http://www.ibm.com/systems/i/infocenter/.

When a program started by a workstation operator sends a DISPLAY to the system operator's message
queue (separate from the workstation), program processing is not suspended.

The location of the output data is dependent upon the type of program initiation as follows:

Method of    Mnemonic-Name Associated with              Mnemonic-Name    UPON Phrase
Initiation   SYSTEM-CONSOLE                             Associated with  Omitted

```cobol

```cobol

```cobol
                                                        REQUESTOR
```

```

```

BATCH        System operator's message queue                             Job log
INTERACTIVE  System operator's message queue            Job log          Workstation


```cobol

```cobol

```cobol
                                                        Workstation
```

```

```

> **IBM Extension**
Format 2 - Local Data Area

This format is used to transfer data to the system-defined local data area created for a job.

DISPLAY Statement - Format 2 - Local Data Area

DISPLAY  identifier-1        UPON mnemonic-name

```cobol

```cobol

```cobol
           literal-1

         FOR identifier-2 1  END-DISPLAY

         literal-2
```

```

```

Notes:


```cobol

```cobol

```cobol
    1 Syntax-checked only.
```

```

```

This format is only applicable when the mnemonic-name in the SPECIAL-NAMES paragraph is associated
with the environment-name LOCAL-DATA.

The conversion and display rules for identifier-1 and literal-1 are described under "Format 1 - Data
Transfer" on page 313. However, the restriction that if the description of identifier-1 contains a TYPE
clause, that the type-name referenced be elementary, does not apply.

Identifier-2 and literal-2 cannot be floating-point data items.

Identifier-1 can be a date-time data item.

Identifier-1 can be a DBCS or national data item.

The DISPLAY statement's literal operands, or the contents of the DISPLAY statement's identifier
operands, are written to the system-defined local data area of the job containing the program that issues
the DISPLAY. The data is written to the local data area according to the rules of the MOVE statement for a
group move, without the CORRESPONDING phrase, and without padding on the right with spaces.

The FOR phrase, when specified, is syntax checked during compilation but is treated as comments during
execution. The value of literal-2 or identifier-2 indicates the program device name of the device that is
writing data to the local data area. There is only one local data area for each job, and all devices in a job
access the same local data area. Literal-2, if specified, must be nonnumeric and 10 characters or less
in length, and identifier-2, if specified, must refer to an alphanumeric data item 10 characters or less in
length.

For more information about the local data area, see the CL Programming manual and the IBM Rational
Development Studio for i: ILE COBOL Programmer's Guide.
> **End of IBM Extension**
> **IBM Extension**
Format 4 - Session I/O

This format is used to transfer data to the ILE common session manager.
DISPLAY Statement - Format 4 - Session I/O

DISPLAY        identifier-1

```cobol

```cobol

```cobol
                 literal-1
                                         UPON DISPLAY

               NO ADVANCING              END-DISPLAY

         WITH
```

```

```

This format is only applicable when the UPON DISPLAY phrase is specified or the CONSOLE IS DISPLAY
clause is specified in the SPECIAL-NAMES paragraph.

The DISPLAY statement's literal operands or the contents of the DISPLAY statement's identifier operands,
are written to the ILE common session manager. The data is written to the session manager according to
the rules outlined in format 1 -- Data Transfer (refer to the description of identifier-1 and literal-1 under
"Format 1 - Data Transfer" on page 313). If the contents of identifier-1 or literal-1 span more than one
line, writing of data continues at the first position of the next line of the ILE common session manager.

If the WITH NO ADVANCING phrase is not specified a new line character is written to the session
manager; if it is specified, the session manager will be positioned immediately following the last character
of the last operand displayed.

Identifier-1 can be date-time data item.

Identifier-1 can be a DBCS or national data item. If identifier-1 is national item, the output data will be
converted to the code set specified by the job's current CCSID.
> **End of IBM Extension**
DIVIDE Statement


```cobol

```cobol

```cobol
         The DIVIDE statement divides one numeric data item into or by one or more others, and stores the result
         in the quotient and remainder.
```

```

```

DIVIDE Statement - Format 1 - INTO

DIVIDE       identifier-1  INTO     identifier-2

```cobol

```cobol

```cobol
               literal-1
                                                           ROUNDED

                        SIZE ERROR imperative-statement-1
        ON

        NOT                SIZE ERROR imperative-statement-2        END-DIVIDE

                      ON
```

```

```

In Format 1, the value of identifier-1 or literal-1 is divided into the value of identifier-2; the quotient is
then placed in identifier-2. This process is repeated for each successive occurrence of identifier-2.

DIVIDE Statement - Format 2 - INTO GIVING

DIVIDE       identifier-1  INTO     identifier-2           GIVING


```cobol

```cobol

```cobol
             literal-1              literal-2

        identifier-3

                           ROUNDED

                        SIZE ERROR imperative-statement-1
        ON

        NOT                SIZE ERROR imperative-statement-2        END-DIVIDE

                      ON
```

```

```

In Format 2, the value of identifier-1 or literal-1 is divided into the value of identifier-2 or literal-2. The
value of the quotient is stored in each data item referenced by identifier-3.

DIVIDE Statement - Format 3 - BY GIVING

DIVIDE       identifier-1  BY       identifier-2  GIVING


```cobol

```cobol

```cobol
             literal-1              literal-2

        identifier-3

                           ROUNDED

                        SIZE ERROR imperative-statement-1
        ON

        NOT                SIZE ERROR imperative-statement-2        END-DIVIDE

                      ON

                                                                    Procedure Division 325
```

```

```

In Format 3, the value of identifier-1 or literal-1 is divided by the value of identifier-2 or literal-2. This
quotient is stored in each data item referenced by identifier-3.

DIVIDE Statement - Format 4 - INTO GIVING REMAINDER

DIVIDE       identifier-1  INTO          identifier-2      GIVING identifier-3


```cobol

```cobol

```cobol
             literal-1                   literal-2

                           REMAINDER identifier-4

        ROUNDED

                        SIZE ERROR imperative-statement-1
        ON

        NOT                SIZE ERROR imperative-statement-2  END-DIVIDE

                 ON
```

```

```

In Format 4, the value of identifier-1 or literal-1 is divided into identifier-2 or literal-2. This quotient is
stored in identifier-3, and the value of the remainder is stored in identifier-4.

DIVIDE Statement - Format 5 - BY GIVING REMAINDER

DIVIDE       identifier-1  BY            identifier-2  GIVING identifier-3


```cobol

```cobol

```cobol
             literal-1                   literal-2

                           REMAINDER identifier-4

        ROUNDED

                        SIZE ERROR imperative-statement-1
        ON

        NOT                SIZE ERROR imperative-statement-2  END-DIVIDE

                 ON
```

```

```

In Format 5, the value of identifier-1 or literal-1 is divided by identifier-2 or literal-2. This quotient is
stored in identifier-3, and the value of the remainder is stored in identifier-4.

For all Formats:

identifier-1, identifier-2

```cobol

```cobol

```cobol
     Must be an elementary numeric item.
```

```

```

identifier-3, identifier-4

```cobol

```cobol

```cobol
     Must be an elementary numeric or numeric-edited item.
```

```

```

literal1, literal2

```cobol

```cobol

```cobol
     Must be a numeric literal.
```

```

```

The composite of operands is determined by superimposing all of the receiving data items, excluding the
REMAINDER data item. For more information on the composite of operands, see the "Size of Operands"
on page 257.
> **IBM Extension**
In Formats 1 through 3, floating-point data items and literals can be used anywhere that a numeric data
item or literal can be specified.

In Formats 4 and 5, floating-point data items or literals cannot be used.
> **End of IBM Extension**
Any subscripts for identifier-4 in the REMAINDER phrase are evaluated after the result of the divide
operation is stored in identifier-3 of the GIVING phrase.

SIZE ERROR Phrases

Divide by zero will trigger ON SIZE ERROR if ON SIZE ERROR is coded, otherwise the result of the division
by zero is undefined.

For Formats 1, 2, and 3, see "SIZE ERROR Phrases" on page 256.

For Formats 4 and 5, if the size error occurs in the quotient, no remainder calculation is meaningful.
Therefore, the contents of the quotient field (identifier-3) and the remainder field (identifier-4) are
unchanged.

If size error occurs in the remainder, the contents of the remainder field (identifier-4) are unchanged.

In either of these cases, you must analyze the results to determine which situation has actually occurred.

For information on the NOT ON SIZE ERROR phrase, see page "NOT ON SIZE ERROR" on page 256.

END-DIVIDE Phrase

This explicit scope terminator delimits the scope of the DIVIDE statement. END-DIVIDE converts a
conditional DIVIDE statement into an imperative statement so that it can be nested in another conditional
statement.

For more information, see "Delimited Scope Statements" on page 252.
> **IBM Extension**
DROP Statement

The DROP statement releases a program device that has been acquired by a TRANSACTION file.
DROP Statement - Format

DROP  identifier  FROM file-name


```cobol

```cobol

```cobol
      literal

                                                                               Procedure Division 327
         literal, identifier
              Literal or the contents of identifier indicates the program device name of the device to be dropped.
              Literal, if specified, must be nonnumeric and 10 characters or less in length. Identifier, if specified,
              must refer to an alphanumeric data item, 10 characters or less in length.

         file-name
              File-name must refer to a file with an organization of TRANSACTION, and the file must be open in
              order to be used in the DROP statement. If no DROP statement is issued, program devices attached to
              a TRANSACTION file are implicitly released when that file is finally closed.

         Program devices specified in a DROP statement must have been acquired by the TRANSACTION file,
         either through an explicit ACQUIRE or through an implicit ACQUIRE at OPEN time.
         After successful execution of the DROP statement, the program device is no longer available for input
         or output operations through the TRANSACTION file. The device may be reacquired if necessary. The
         contents of the record area associated with a released program device are no longer available, even if the
         device is reacquired.
         If the DROP statement is unsuccessful, any applicable USE AFTER EXCEPTION/ERROR procedures are
         executed.
         The DROP statement can also be used as an aid in recovering from I-O errors. For more information,
         see the Transaction File Recovery procedures in the IBM Rational Development Studio for i: ILE COBOL
         Programmer's Guide.
```

```

```

> **End of IBM Extension**
END-EVALUATE Phrase

This explicit scope terminator serves to delimit the scope of the EVALUATE statement. END-EVALUATE
permits a conditional EVALUATE statement to be nested in another conditional statement. For more
information, see "Delimited Scope Statements" on page 252.


```cobol

```cobol

```cobol
                                                                                                               Procedure Division 331
      Determining Values

         The execution of the EVALUATE statement operates as if each selection subject and selection object were
         evaluated and assigned a numeric or nonnumeric value, a range of numeric or nonnumeric values, or a
         truth value. These values are determined as follows:

          Any selection subject specified by identifier-1, identifier-2,... and any selection object specified by
           identifier-3 and/or identifier-5 without the NOT or THRU phrase, are assigned the value and class of the
           data item that they reference.

          Any selection subject specified by literal-1, literal-2,... and any selection object specified by literal-3
           and/or literal-5 without the NOT or THRU phrase, are assigned the value and class of the specified
           literal. If literal-3 and/or literal-5 is the figurative constant ZERO, it is assigned the class of the
           corresponding selection subject.

          Any selection subject in which expression-1, expression-2,... is specified as an arithmetic expression,
           and any selection object without the NOT or THRU phrase in which arithmetic-expression-1 and/or
           arithmetic-expression-3 is specified, are assigned numeric values according to the rules for evaluating
           an arithmetic expression. (See "Arithmetic Expressions" on page 231.)

           Note: Comparing one arithmetic expression to another is system-specific. The truth status of the
           comparison may depend on the intermediate results created on that system.

          Any selection subject in which expression-1, expression-2, ... is specified as a conditional expression,
           and any selection object in which condition-1 and/or condition-2 is specified, are assigned a truth value
           according to the rules for evaluating conditional expressions. (See "Conditional Expressions" on page
           233.)

          Any selection subject or any selection object specified by the words TRUE or FALSE is assigned a truth
           value. The truth value "true" is assigned to those items specified with the word TRUE, and the truth
           value "false" is assigned to those items specified with the word FALSE.

          Any selection object specified by the word ANY is not further evaluated.

          If the THRU phrase is specified for a selection object without the NOT phrase, the range of values is all
           values that, when compared to the selection subject, are greater than or equal to the first operand and
           less than or equal to the second operand, according to the rules for comparison. If the first operand is
           greater than the second operand, there are no values in the range.

           Note: Results of comparisons with nonnumeric operands may not be consistent across systems, if the
           comparisons depend on the system's native collating sequence.

          If the NOT phrase is specified for a selection object, the values assigned to that item are all values not
           equal to the value, or range of values, that would have been assigned to the item had the NOT phrase
           been omitted.

      Comparing Selection Subjects and Objects

         The execution of the EVALUATE statement then proceeds as if the values assigned to the selection
         subjects and selection objects were compared to determine whether any WHEN phrase satisfies the set of
         selection subjects. This comparison proceeds as follows:

         1. Each selection object within the set of selection objects for the first WHEN phrase is compared to
             the selection subject having the same ordinal position within the set of selection subjects. One of the
             following conditions must be satisfied if the comparison is to be satisfied:

              a. If the items being compared are assigned numeric or nonnumeric values, or a range of numeric
                 or nonnumeric values, the comparison is satisfied if the value, or one value in the range of values,
                 assigned to the selection object is equal to the value assigned to the selection subject, according to
                 the rules for comparison.

              b. If the items being compared are assigned truth values, the comparison is satisfied if the items are
                 assigned identical truth values.

              c. If the selection object being compared is specified by the word ANY, the comparison is always
                 satisfied, regardless of the value of the selection subject.

         2. If the above comparison is satisfied for every selection object within the set of selection objects being
             compared, the WHEN phrase containing that set of selection objects is selected as the one satisfying
             the set of selection subjects.

         3. If the above comparison is not satisfied for every selection object within the set of selection objects
             being compared, that set of selection objects does not satisfy the set of selection subjects.

         4. This procedure is repeated for subsequent sets of selection objects in the order of their appearance in
             the source program, until either a WHEN phrase satisfying the set of selection subjects is selected or
             until all sets of selection objects are exhausted.

      Executing the EVALUATE Statement

         After the comparison operation is completed, execution of the EVALUATE statement proceeds as follows:
          If a WHEN phrase is selected, execution continues with the first imperative-statement-1 following

           the selected WHEN phrase. Note that multiple WHEN statements are allowed for a single imperative-
           statement-1.
          If no WHEN phrase is selected and a WHEN OTHER phrase is specified, execution continues with
           imperative-statement-2.
          If no WHEN phrase is selected and no WHEN OTHER phrase is specified, execution continues with the
           next executable statement following the scope delimiter.
          The scope of execution of the EVALUATE statement is terminated when execution reaches the end of
           the scope of the selected WHEN phrase or WHEN OTHER phrase, or when no WHEN phrase is selected
           and no WHEN OTHER phrase is specified.
```

```

```

EXIT Statement


```cobol

```cobol

```cobol
         The EXIT statement provides a common end point for one or more paragraphs or performed procedures.

      Format 1 (simple)

         The format 1 EXIT statement provides a common end point for a series of paragraphs.
         Format 1

                EXIT

         The EXIT statement assigns a name to a given point in a program. The EXIT statement has no other
         effect on the compilation or execution of the program. The EXIT statement must be preceded by a
         paragraph-name and must appear in a sentence by itself. This sentence must be the only sentence in the
         paragraph.
         The EXIT statement is useful for documenting the end point in a series of paragraphs. If an EXIT
         paragraph is written as the last paragraph in a declarative procedure or a series of performed procedures,
         it identifies the point to which control is transferred:
          When control reaches an EXIT paragraph that is the end of a range of procedures governed by an active

           PERFORM or USE statement, control is transferred in accordance with the rules for that PERFORM or
           USE statement.
          When control reaches an EXIT paragraph that is not the end of a range of procedures governed by an
           active PERFORM or USE statement, control passes through the EXIT statement to the first statement of
           the next paragraph.
         Without an EXIT statement, the end of the sequence is difficult to determine, unless you know the logic of
         the program.

                                                                                                                        Procedure Division 333
```

```

```

Format 2 (program)

The EXIT PROGRAM statement specifies the end of a called program and returns control to the calling
program. It must not be used in the range of a global declarative unless it is in a different program called
by the statement in the range of the global declarative.

Format 2

EXIT PROGRAM


```cobol

```cobol

```cobol
                     AND CONTINUE RUN UNIT 1
```

```

```

Notes:

```cobol

```cobol

```cobol
    1 IBM Extension
```

```

```

AND CONTINUE RUN UNIT

```cobol

```cobol

```cobol
     Exits the called program without stopping the run unit.
```

```

```

If control reaches an EXIT PROGRAM statement in a program that does not possess the INITIAL attribute
while operating under the control of a calling program, control returns to the CALL statement of the calling
program.

The program state of the calling program is identical to that which existed at the time it executed the CALL
statement except that the contents of data items and the contents of the data files shared between the
two programs may have been changed. The program state of the called program is not altered except that
the ends of the ranges of all PERFORM statements executed by that called program are considered to
have been reached.

The execution of an EXIT PROGRAM statement in a called program that possesses the INITIAL attribute
performs an implicit CANCEL of the referenced program.

If control reaches an EXIT PROGRAM statement without the continue phrase in the main program, control
passes through the exit point to the next executable statement.

The EXIT PROGRAM statement should appear as the last statement in a series of imperative statements
within a sentence.

When there is no next executable statement in a called program, an implicit EXIT PROGRAM statement is
assumed, and executed.

The RETURN-CODE special register can be used to pass return code information from a program to its
caller. See "RETURN-CODE Special Register" on page 442 for further information.
> **IBM Extension**
AND CONTINUE RUN UNIT Phrase

If control reaches an EXIT PROGRAM statement with the continue phrase in the main program, control
passes to the CALL statement of the calling program. In a named activation group:

 The activation group remains active

 The main program is left in its last used state, except that the ends of the ranges of all PERFORM
  statements executed by that called program are considered to have been reached.

However, in a *NEW activation group when a main program returns control to the caller, the activation
group is ended. The activation group will close all files scoped to the activation group. Any pending
commit operation scoped to the activation group will be implicitly committed. All resources allocated to
the activation group will be returned back to the system. As a result of the activation group ending, all
programs that were active in the activation group are placed in their initial state.
> **End of IBM Extension**
> **IBM Extension**
Format 6 (procedure)

The EXIT PARAGRAPH statement controls the exit from the middle of a paragraph without executing any
following statements within the paragraph. The EXIT SECTION statement controls the exit from a section
without executing any following statements within the section.

Format 6   PARAGRAPH

```cobol

```cobol

```cobol
             SECTION
     EXIT
```

```

```

EXIT PARAGRAPH

When an EXIT PARAGRAPH statement is executed, control is passed to an implicit CONTINUE statement
that immediately follows the last explicit statement of the current paragraph. This return mechanism
supersedes any other return mechanisms that are associated with language elements, such as PERFORM,
SORT, and USE for that paragraph.

EXIT SECTION

The EXIT SECTION statement can be specified only in a section.
When an EXIT SECTION statement is executed, control is passed to an unnamed empty paragraph that
immediately follows the last paragraph of the current section. This return mechanism supersedes any
other return mechanisms that are associated with language elements, such as PERFORM, SORT, and USE
for that section.
> **End of IBM Extension**
> **IBM Extension**
GOBACK Statement


```cobol

```cobol

```cobol
         The GOBACK statement functions like the EXIT PROGRAM statement when it is coded as part of a
         program that is a subprogram in a COBOL run unit, and like the STOP RUN statement when coded in a
         program that is a main program in a COBOL run unit.

         The GOBACK statement specifies the logical end of a called program.

         GOBACK Statement - Format

                GOBACK

         A GOBACK statement should appear as the only statement, or as the last of a series of imperative
         statements, in a sentence because statements following the GOBACK statement are not executed.

         If control reaches a GOBACK statement while a CALL statement is active, control returns to the point in
         the calling program immediately following the CALL statement, as in the EXIT PROGRAM statement.
```

```

```

The RETURN-CODE special register can be used to pass return code information before executing a
GOBACK statement. See "RETURN-CODE Special Register" on page 442.

In a multi-threaded environment (for example, when the THREAD(SERIALIZE) PROCESS option has been
specified), the GOBACK statement returns to the caller of the program without terminating the thread and
run unit. For further information, see the chapter on Preparing ILE COBOL Programs for Multithreading in
the IBM Rational Development Studio for i: ILE COBOL Programmer's Guide.

For further information about COBOL run units, see the chapter on Calling and Sharing Data Between ILE
COBOL Programs in the IBM Rational Development Studio for i: ILE COBOL Programmer's Guide.
> **End of IBM Extension**
```cobol

```cobol

```cobol
     If 1, control is transferred to the first statement in the procedure named by the first occurrence of
     procedure-name-1;

     If 2, control is transferred to the first statement in the procedure named by the second occurrence of
     procedure-name-1, and so forth.

     If the value of identifier is anything other than a value within the range of 1 through n (where n is the
     number of procedure-names specified in this GO TO statement), no control transfer occurs. Instead,
     control passes to the next statement in the normal sequence of execution.
```

```

```

Altered GO TO

The altered GO TO statement transfers control to the first statement of the paragraph named in the ALTER
statement.

An ALTER statement referring to the paragraph containing this GO TO statement must have been
executed before this GO TO statement is executed. You cannot specify the altered GO TO statement
in a program that has the RECURSIVE attribute.

GO TO Statement - Format 3 - Altered

GO             .


```cobol

```cobol

```cobol
    TO
```

```

```

The altered GO TO statement can not be specified in a program that has the RECURSIVE attribute.

IF Statement


```cobol

```cobol

```cobol
         The IF statement evaluates a condition and provides for alternative actions in the object program,
         depending on the evaluation.
         IF Statement -- Format

                IF condition
                                                   THEN

           statement-1
        NEXT SENTENCE

                                         ELSE     statement-2
                                               NEXT SENTENCE

        statement-1     ELSE             statement-2
                                                   END-IF
                                                           END-IF
```

```

```

The scope of an IF statement can be terminated by any of the following:
 An END-IF phrase at the same level of nesting
 A separator period

 If nested, by an ELSE phrase associated with an IF statement at a higher level of nesting

condition

```cobol

```cobol

```cobol
     May be any simple or complex condition, as described in "Conditional Expressions" on page 233.
```

```

```

statement-1, statement-2

```cobol

```cobol

```cobol
     Can be any one of the following:

      An imperative statement
      A conditional statement
      An imperative statement followed by a conditional statement
```

```

```

NEXT SENTENCE

```cobol

```cobol

```cobol
     If the END-IF phrase is specified, the NEXT SENTENCE phrase must not be specified.
```

```

```

> **IBM Extension**

```cobol

```cobol

```cobol
     NEXT SENTENCE can be specified with END-IF.
```

```

```

> **End of IBM Extension**
```cobol

```cobol

```cobol
      FILLER Phrase

         When the FILLER phrase is specified, the receiving elementary data items that have an explicit or implicit
         FILLER clause will be initialized.

      VALUE Phrase

         When the VALUE phrase is specified:
          If ALL is specified in the VALUE phrase, it is as if all of the categories listed in category-name were

           specified.
          The same category cannot be repeated in a VALUE phrase.

      REPLACING Phrase

         When the REPLACING phrase is used:
          The category of identifier-2 or literal-1 must be compatible with the category indicated in the

           corresponding REPLACING phrase, according to the rules for MOVE.
```

```

```

> **IBM Extension**

```cobol

```cobol

```cobol
           A floating-point data item or floating-point literal is treated as if it is in the NUMERIC category.
```

```

```

> **End of IBM Extension**
```cobol

```cobol

```cobol
          SPACE is the implied sending field for DBCS and national items.
          ZERO is the implied sending field for numeric, and numeric-edited items.

      INITIALIZE Statement Rules

         The receiving operands of these implicit statements are defined in rule 1 and the sending operands are
         defined in rule 2.
         1. The receiving operand in each implicit MOVE statement is determined by applying the rules a, b, and

             c in the order they appear below. Note that if a data item is not excluded as a receiver by a particular
             rule, it may be excluded as a receiver when a subsequent rule is applied. For example, if a data item is
             not excluded by rule a, that data item may still be excluded by rule b or rule c.
              a. First, the following data items are excluded as receiving operands:

                  Any identifiers that are not valid receiving operands of a MOVE statement.
                  Elementary data items that have an explicit or implicit FILLER clause if the FILLER phrase is not

                    specified.
                  Any elementary data item subordinate to identifier-1 whose data description entry contains a

                    REDEFINES or RENAMES clause or is subordinate to a data item whose data description entry
                    contains a REDEFINES clause. However, identifier-1 might itself have a REDEFINES clause or be
                    subordinate to a data item with a REDEFINES clause.
              b. Second, an elementary data item is a possible receiving item in either of the following cases:

                  It is explicitly referenced by identifier-1.
                  It is contained within the group data item referenced by identifier-1. If the elementary data item

                    is a table element, each occurrence of the elementary data item is a possible receiving operand.
              c. Finally, each possible receiving operand is a receiving operand if at least one of the following

                 conditions is true:
                  The VALUE phrase is specified, the category of the elementary data item is one of the categories

                    specified or implied in the VALUE phrase, and either of the following conditions is true:
                    - A data-item format VALUE clause is specified in the data description entry of the elementary

                       data item.
                    - A table format VALUE clause is specified in the data description entry of the elementary item

                       and that VALUE clause specifies a value for the particular occurrence of the elementary data
                       item.
                  The REPLACING phrase is specified and the category of the elementary data item is one of the
                    categories specified in the REPLACING phrase.
                  The DEFAULT phrase is specified.
                  Neither the REPLACING phrase nor the VALUE phrase is specified.
         2. The sending operand in each implicit MOVE statement is determined as follows:
              If the data item qualifies as a receiving operand because of the VALUE phrase, the sending operand
               is determined by the literal in the VALUE clause specified in the data description entry of the data
               item. If the data item is a table element, the literal in the VALUE clause that corresponds to the
               occurrence being initialized determines the sending operand. The actual sending operand is a literal
               that, when moved to the receiving operand with a MOVE statement, produces the same result as the
               initial value of the data item as produced by the application of the VALUE clause.
              If the data item does not qualify as a receiving operand because of the VALUE phrase, but does
               qualify because of the REPLACING phrase, the sending operand is the literal-1 or identifier-2
               associated with the category specified in the REPLACING phrase.
              If the data item does not qualify in accordance with the preceding two rules, the sending operand
               used depends on the category of the receiving operand as follows:
               - SPACE is the implied sending item for receiving items of category alphabetic, alphanumeric,
                   alphanumeric-edited, DBCS, DBCS-edited, national, or national-edited.
               - ZERO is the implied sending item for receiving items of category numeric or numeric-edited.
```

```

```

INSPECT Statement


```cobol

```cobol

```cobol
         The INSPECT statement specifies that characters in a data item are to be counted (tallied), or replaced (or
         both).
          It will count the occurrence of a specific character (alphabetic, numeric, or special character) in a data

           item.
          It will fill all or portions of a data item with spaces or zeros.
          It will translate characters from one collating sequence to another.

                                                                                                                        Procedure Division 343
```

```

```

INSPECT Statement - Format 1

INSPECT Statement - Format 1


```cobol

```cobol

```cobol
     INSPECT identifier-1 TALLYING
```

```

```

identifier-2 FOR                          CHARACTERS             phrase 1


```cobol

```cobol

```cobol
                                                ALL              phrase 2
                                            LEADING
```

```

```

phrase 1           INITIAL

```cobol

```cobol

```cobol
                                          identifier-4
           BEFORE                           literal-2
            AFTER
```

```

```

phrase 2

identifier-3                      BEFORE                                   identifier-4
  literal-1                        AFTER                                     literal-2


```cobol

```cobol

```cobol
                                                        INITIAL
```

```

```

INSPECT Statement - Format 2

INSPECT Statement - Format 2


```cobol

```cobol

```cobol
     INSPECT identifier-1 REPLACING

                   CHARACTERS BY         identifier-5            phrase 1
                                           literal-3

                      ALL                              phrase 2
                   LEADING

                     FIRST
```

```

```

phrase 1           INITIAL                identifier-4

```cobol

```cobol

```cobol
                                            literal-2
           BEFORE
            AFTER
```

```

```

phrase 2

identifier-3             BY       identifier-5

literal-1                         literal-3


```cobol

```cobol

```cobol
                         BEFORE     INITIAL                   identifier-4
                          AFTER                                 literal-2
```

```

```

INSPECT Statement - Format 3

INSPECT Statement - Format 3


```cobol

```cobol

```cobol
     INSPECT identifier-1 TALLYING
```

```

```

identifier-2 FOR                             CHARACTERS                phrase 1

```cobol

```cobol

```cobol
                                                                         phrase 2
                                                    ALL
                                                LEADING
```

```

```

REPLACING                        CHARACTERS BY                identifier-5            phrase 1

```cobol

```cobol

```cobol
                                                                literal-3

                                                      ALL                   phrase 3
                                                  LEADING
```

```

```

phrase 1                 INITIAL

```cobol

```cobol

```cobol
                                                    FIRST
           BEFORE
            AFTER                               identifier-4
                                                  literal-2
```

```

```

phrase 2


```cobol

```cobol

```cobol
           identifier-3           BEFORE                      INITIAL       identifier-4
             literal-1             AFTER                                      literal-2
```

```

```

phrase 3


```cobol

```cobol

```cobol
                                                                                                Procedure Division 345
```

```

```

identifier-3  BY      identifier-5

literal-1             literal-3


```cobol

```cobol

```cobol
              BEFORE  INITIAL            identifier-4
               AFTER                       literal-2
```

```

```

INSPECT Statement - Format 4

INSPECT Statement - Format 4

INSPECT identifier-1 CONVERTING          identifier-6  TO  identifier-7

```cobol

```cobol

```cobol
                                                             literal-5
                                         literal-4

              BEFORE  INITIAL            identifier-4
               AFTER                       literal-2
```

```

```

identifier-1

```cobol

```cobol

```cobol
     Is the inspected item; an elementary or group item with USAGE DISPLAY.

     In Format-1, identifier-1 is a sending item. In the other formats, it is treated as a sending data item for
     the purpose of determining its length.
```

```

```

identifier-2

```cobol

```cobol

```cobol
     Must be an elementary numeric data item.
```

```

```

identifier-3 . . . identifier-7

```cobol

```cobol

```cobol
     Must be elementary data items with USAGE DISPLAY.

     For use in the INSPECT statement, the content of each data item referenced by all identifiers except
     identifier-2 (the count field) is treated as follows:

     ALPHABETIC OR ALPHANUMERIC ITEM
          Treated as a character string.

     ALPHANUMERIC-EDITED, NUMERIC-EDITED, OR UNSIGNED NUMERIC (EXTERNAL DECIMAL)
     ITEM

          Treated as if defined as alphanumeric with the INSPECT statement referring to the alphanumeric
          item.

     SIGNED NUMERIC (EXTERNAL DECIMAL) ITEM
          Treated as if moved to an unsigned external decimal item of the same length, and then redefined
          as alphanumeric, with the INSPECT statement referring to the alphanumeric item. If the sign is a
          separate character, the byte containing the sign is not examined and, therefore, not replaced.
```

```

```

literal-1 . . . literal-5

```cobol

```cobol

```cobol
     Must be nonnumeric and may be any figurative constant that does not begin with the word ALL. If
     literal-1, literal-2, or literal-4 is a figurative constant, it refers to an implicit one character data item.
```

```

```

INSPECT Statement Considerations
> **IBM Extension**
If any identifiers or literals other than identifier-2 (the count field) are DBCS items, then all of them must
be DBCS items.

Identifier-2 cannot be a DBCS item. DBCS characters, not bytes of data, are tallied in identifier-2.
All identifiers, except identifier-2 (the count field), can be external floating-point items. External floating-
point items are treated as if redefined as alphanumeric with the INSPECT statement referring to the
alphanumeric item.
> **End of IBM Extension**
```cobol

```cobol

```cobol
         MERGE Statement -- Format

                MERGE file-name-1

                        ASCENDING                                            data-name-1

             ON         DESCENDING                                      KEY
                                                                      IS
                                                                                               USING

                                                    SEQUENCE                 alphabet-name

             COLLATING
```

```

```

file-name-2             file-name-3                                   OUTPUT PROCEDURE Phrase


```cobol

```cobol

```cobol
                                                                   GIVING    file-name-4
                                                    procedure-name-1
```

```

```

OUTPUT PROCEDURE Phrase


```cobol

```cobol

```cobol
     OUTPUT PROCEDURE
                                                IS

             THROUGH                                procedure-name-2
                THRU
```

```

```

file-name-1

```cobol

```cobol

```cobol
     The name given in the SD entry that describes the record.

     No file-name may be repeated in the MERGE statement.

     Do not specify a pair of file names in the MERGE statement that already share storage through a SAME
     AREA, SAME SORT AREA, or SAME SORT-MERGE AREA clause. However, you may specify file names in
     the MERGE statement that share the SAME RECORD AREA clause if they are also associated with the
     GIVING clause (file-name-4).
```

```

```

When the MERGE statement is executed, all records contained in file-name-2, file-name-3,... are
accepted by the merge program and then merged according to the key(s) specified.

Null-capable fields are supported, but null values are only supported for DATABASE files that have
ALWNULL specified on their ASSIGN clause.

ASCENDING/DESCENDING KEY Phrase

This phrase specifies that records are to be processed in an ascending or descending sequence
(depending on the phrase specified), based on the specified merge keys.

data-name-1

```cobol

```cobol

```cobol
     Is a key data-name. Records are processed in ascending or descending order on this key.
```

```

```

Data-name-1 specifies the KEY data item on which the merge is based. Each such data-name identifies a
data item in a record associated with file-name-1. The data-names following the word KEY are listed from
left to right in the MERGE statement in order of decreasing significance without regard to how they are
divided into KEY phrases. The left-most data-name is the major key, the next data-name is the next most
significant key, and so forth.

The following rules apply:

 A specific KEY data item must be physically located in the same position and have the same data format
  in each input file; however, it need not have the same data-name.

 If file-name-1 has more than one record description, the KEY data items need be described in only one
  of the record descriptions.

 If file-name-1 contains variable-length records, all of the KEY data-items must be contained within
  the first n character positions of the record, where n equals the minimum record size specified for
  file-name-1.

 KEY data items must not contain an OCCURS clause or be subordinate to an item that contains an
  OCCURS clause.

 KEY data items can be qualified, but they cannot be subscripted or indexed.
 KEY data items cannot be variably-located.
> **IBM Extension**
 KEY data items can be floating-point or date-time items.
 KEY data items can be reference modified, but they cannot be subscripted or indexed.
> **End of IBM Extension**
```cobol

```cobol

```cobol
         The key comparisons are performed according to the rules for comparison of operands in a relation
         condition (see "Relation Condition" on page 237).

      COLLATING SEQUENCE Phrase

         This phrase specifies the collating sequence to be used in nonnumeric comparisons for the KEY data
         items in this merge operation.

         alphabet-name
              Must be specified in the SPECIAL-NAMES paragraph ALPHABET clause. Any one of the alphabet-name
              clause phrases can be specified with the following results:

               When NATIVE is specified, the EBCDIC collating sequence is used for all nonnumeric comparisons.
               When NLSSORT is specified, the collating sequence is determined by the LANGID and SRTSEQ

                parameters of the CRTCBLMOD and CRTBNDCBL commands.
               When the literal phrase is specified, the collating sequence established by the specification of

                literals in the alphabet-name clause is used for all nonnumeric comparisons.
               When STANDARD-1 is specified, the ASCII collating sequence is used for all nonnumeric

                comparisons.
               When STANDARD-2 is specified, the International Reference Version of the ISO 7-bit code defined

                in International Standard 646, 7-bit Coded Character Set for Information Processing Interchange is
                used.

         When the COLLATING SEQUENCE phrase is omitted, the PROGRAM COLLATING SEQUENCE clause (if
         specified) in the OBJECT-COMPUTER paragraph specifies the collating sequence to be used.

         When both the COLLATING SEQUENCE phrase and the PROGRAM COLLATING SEQUENCE clause are
         omitted, the EBCDIC collating sequence is used.

      USING Phrase

         file-name-2, file-name-3, ...
              Specifies input files.

         When the USING phrase is specified, all the records on file-name-2, file-name-3,... (that is, the input files)
         are transferred automatically to file-name-1. At the time the MERGE statement is executed, these files
         must not be open; the compiler generates code that opens, reads and closes the input files automatically.
         If EXCEPTION/ERROR procedures are specified for these files, the COBOL compiler makes the necessary
         linkage to these procedures.

         All input files must be described in an FD entry in the Data Division, and their record descriptions must
         describe records of the same size as the record described for the merge file. If the elementary items that
         make up these records are not identical, input records must have an equal number of character positions
         as the merge record.

         The input files must have sequential, relative or indexed organization.
```

```

```

If file-name-1 contains variable length records, the size of the records contained in the input files must
be no less than the smallest record nor greater than the largest record described for file-name-1. If
file-name-1 contains fixed-length records, the size of the records contained in the input files must be no
greater than the largest record described for file-name-1.

GIVING Phrase

file-name-4, ...

```cobol

```cobol

```cobol
     Specifies input files.
```

```

```

When the GIVING phrase is specified, all the merged records in file-name-1 are automatically transferred
to the output file (file-name-4). At the start of execution of the MERGE statement, the file referenced
by file-name-4 must not be open. For each of the files referenced by file-name-4, the execution of the
MERGE statement causes the following actions to be taken:

1. The processing of the file is initiated. The initiation is performed as if an OPEN statement with the

```cobol

```cobol

```cobol
    OUTPUT phrase had been executed.
```

```

```

2. The merged logical records are returned and written onto the file. Each record is written as if a

```cobol

```cobol

```cobol
    WRITE statement without any optional phrases had been executed. The records overwrite the previous
    contents, if any, of the file.
```

```

```

> **IBM Extension**

```cobol

```cobol

```cobol
    If file-name-1 is a logical database file, the records are added to the end of the file.
```

```

```

> **End of IBM Extension**
MOVE Statement


```cobol

```cobol

```cobol
         The MOVE statement transfers data between areas of storage.
```

```

```

MOVE Statement - Format 1

MOVE Statement - Format 1

MOVE  identifier-1  TO                   identifier-2


```cobol

```cobol

```cobol
      literal-1
```

```

```

MOVE Statement - Format 2

MOVE Statement -- Format 2

MOVE  CORRESPONDING         identifier-1 TO identifier-2


```cobol

```cobol

```cobol
      CORR
```

```

```

identifier-1, literal-1

```cobol

```cobol

```cobol
     Sending item.
```

```

```

identifier-2

```cobol

```cobol

```cobol
     Receiving item or items.
```

```

```

In Format 1, all identifiers may be either group or elementary items. The data in the sending item is
moved into the data item referenced by each identifier-2 in the order in which identifier-2 is specified. See
"Elementary Moves" on page 358 and "Group Moves" on page 363.

In Format 2, identifier-1 and identifier-2 must be group items. Selected items in identifier-1 are
moved to identifier-2, according to the rules for the CORRESPONDING phrase described on page
"CORRESPONDING Phrase" on page 254.

MOVE Statement Rules
> **IBM Extension**
If either the sending or receiving item is a DBCS data-item, then both must be DBCS items. The DBCS
sending item can also be a DBCS literal or the figurative constant SPACE. No data conversion is done; the
data is either truncated or padded with DBCS spaces on the right.
> **End of IBM Extension**
The evaluation of the length of the sending or receiving item may be affected by the DEPENDING ON
phrase of the OCCURS clause (see "OCCURS Clause" on page 172).

Any length evaluation, subscripting, reference modification, or function associated with the sending item
(identifier-1 or literal-1) is evaluated only once, immediately before the data is moved to the first of the
receiving items. Any length evaluation, subscripting, or reference modification associated with a receiving
item (identifier-2) is evaluated immediately before the data is moved into it.

For example, the result of the statement:

  MOVE A(B) TO B, C(B).

is equivalent to:

  MOVE A(B) TO TEMP.
  MOVE TEMP TO B.
  MOVE TEMP TO C(B).

where TEMP is an intermediate result item. The subscript B has changed in value between the time that
the first move took place and the time that the final move to C(B) is executed.

After execution of a MOVE statement, the sending item contains the same data as before execution
(unless a receiving item overlaps the sending item in storage, in which case the contents are not
predictable).


```cobol

```cobol

```cobol
                                                          Procedure Division 357
      Elementary Moves

         An elementary move is one in which the receiving item is an elementary item, and the sending item is an
         elementary item or a literal. Any necessary conversion of data from one form of internal representation
         to another takes place during the move, along with any specified editing in, or de-editing implied by, the
         receiving item.

         De-editing is the logical removal of all editing characters from a numeric-edited data item in order to
         determine that item's unedited numeric value.
```

```

```

> **IBM Extension**

```cobol

```cobol

```cobol
         De-editing also occurs for items of class date-time. In this case, all separators, and any conversion
         specifiers that are not numeric, are removed from the date-time item, resulting in a numeric value.
```

```

```

> **End of IBM Extension**
```cobol

```cobol

```cobol
         The following rules outline the execution of valid elementary moves. When the receiving item is:

       Alphabetic

          Alignment and any necessary space filling occur as described under "Alignment Rules" on page 137.
          If the size of the sending item is greater than the size of the receiving item, excess characters on the

           right are truncated after the receiving item is filled.
```

```

```

> **IBM Extension**

```cobol

```cobol

```cobol
          If the sending item is national, it will be converted before it is passed to the receiving field. The
           conversion is performed based on the data translation rule described in "National or national-edited" on
           page 361.
```

```

```

> **End of IBM Extension**
Numeric or Numeric-Edited

 If the receiver is numeric, alignment by decimal point and any necessary zero filling take place, as
  described under "Alignment Rules" on page 137.

 If the receiving item is signed, the sign of the sending item is placed in the receiving item, with any
  necessary sign conversion. If the sending item is unsigned, a positive operational sign is generated for
  the receiving item.

 If the receiving item is unsigned, the absolute value of the sending item is moved, and no operational
  sign is generated for the receiving item.

 When the sending item is alphanumeric, the data is moved as if the sending item were described as an
  unsigned integer.
> **IBM Extension**
 When the sending item is floating-point, the data is first converted to either a binary or internal decimal
  representation and is then moved.
> **End of IBM Extension**
> **IBM Extension**

```cobol

```cobol

```cobol
       Floating-Point

          The sending item is converted first to an internal floating-point item, and then moved.
          When data is moved to or from an external floating-point item, the data is converted to or from its

           equivalent internal floating-point value.
          It is possible that when an external floating-point literal is moved to an external floating-point data

           item, the external floating-point data item can receive an inaccurate value. This is because the floating-
           point data type is an approximation. When an external floating-point literal is moved, it is first converted
           to a true floating-point value (IEEE), which can also affect its accuracy.
           For example, consider the following MOVE:

                77 external-float-1 PIC +9(3).9(13)E+9(3).
                        MOVE +123455779012.3453E+297 to external-float-1.
                        DISPLAY "EXTERNAL-FLOAT-1=" external-float-1.

           The displayed result of the MOVE is:

                EXTERNAL-FLOAT-1=+123.4557790123452E+306
```

```

```

> **End of IBM Extension**
> **IBM Extension**

```cobol

```cobol

```cobol
       Boolean

          For a Boolean receiving item, only the first byte of the sending item is moved.
```

```

```

 If the sending item is alphanumeric, the first character of the sending item is moved. The characters "0"
  and "1" are equivalent to the Boolean values B"0" and B"1", respectively.

 If the sending item is ZERO, it is treated as the Boolean literal B"0".
> **End of IBM Extension**
> **IBM Extension**
National or national-edited

A national data item may receive data from an alphabetic, alphanumeric, DBCS, or national data item, and
also from a nonnumeric, DBCS, or national literal, or the figurative constant SPACE/SPACES.
Data moved to such an item is aligned at the leftmost character position and, where necessary, truncated
or padded to the right with the padding character specified in the Padding Character command option or
NTLPADCHAR option of the PROCESS statement. For information about the PROCESS statement, see IBM
Rational Development Studio for i: ILE COBOL Programmer's Guide.
If the data that is being transferred is not national data, it will be converted from its representation in the
sending field according to the data translation rule before it is placed in the receiving field.
The CCSID specified on the National CCSID compiler option or the NTLCCSID PROCESS option is used to
define the national data CCSID.
The following rules determine the CCSID associated with other data items:
 A nonnumeric literal uses the CCSID specified for the program source file.
 A DBCS literal uses the DBCS CCSID corresponding to the CCSID specified for the program source file.
 A single-byte data item, such as alphabetic or alphanumeric, uses the CCSID specified by the second

  item in the CCSID options of the PROCESS statement.
 A DBCS data item uses the CCSID specified by the third item in the CCSID options of the PROCESS

  statement.
> **End of IBM Extension**
> **IBM Extension**
WHEN-COMPILED Special Register

This special register contains the date at the start of compilation. It consists of an alphanumeric data item
with the implicit definition:

01  WHEN-COMPILED GLOBAL PICTURE X(16) USAGE DISPLAY

and format:

MM/DD/YYhh.mm.ss (MONTH/DAY/YEARhour.minute.second)

For example, if compilation began at 2:04 PM on 15 December 1994, WHEN-COMPILED would contain
the value 12/15/9414.04.00.


```cobol

```cobol

```cobol
                                                      Procedure Division 363
         The DATSEP or TIMSEP parameter of job-related commands (such as CHGJOB) specifies the date-
         separation or time-separation character used in the WHEN-COMPILED special register. The DATFMT
         parameter specifies the date format used in the WHEN-COMPILED special register.
         It is valid only as the sending item in a MOVE statement.
         The special register data can be reference-modified only when it is used as a sender data item.
         In nested programs, this special register is implicitly defined in the outermost program.
         Note: The compilation date and time is also accessible using the date and time intrinsic function
         WHEN-COMPILED (see "WHEN-COMPILED" on page 532). That function supports 4-digit year values,
         and provides additional information.
```

```

```

> **End of IBM Extension**
Note: Intermediate results generated during the execution of a MULTIPLY statement are system-specific
and can affect program portability.

ROUNDED Phrase

For Formats 1 and 2, see "ROUNDED Phrase" on page 255.

SIZE ERROR Phrases

For Formats 1 and 2, see "SIZE ERROR Phrases" on page 256.

END-MULTIPLY Phrase

This explicit scope terminator serves to delimit the scope of the MULTIPLY statement. END-MULTIPLY
converts a conditional MULTIPLY statement into an imperative statement. This allows it to be nested in
another conditional statement.
For more information, see "Delimited Scope Statements" on page 252.


```cobol

```cobol

```cobol
                                                                     Procedure Division 365
```

```

```

OPEN Statement


```cobol

```cobol

```cobol
         The OPEN statement initiates the processing of files and checks or writes labels.
         The OPEN statement varies depending on the type of file.

      OPEN Statement - Format 1 - Sequential

         OPEN Statement -- Format 1 -- Sequential
```

```

```

OPEN  INPUT   file-name-1


```cobol

```cobol

```cobol
                                                    REVERSED

                                                           NO REWIND

                                              WITH

      OUTPUT  file-name-2

                                                           NO REWIND

                                              WITH

                                         I-O  file-name-3

              EXTEND                          file-name-4
```

```

```

OPEN Statement - Format 2 - Indexed and Relative

OPEN Statement - Format 2 - Indexed and Relative

OPEN  INPUT   file-name-1


```cobol

```cobol

```cobol
      OUTPUT  file-name-2

      I-O     file-name-3
```

```

```

For relative files only, the OPEN statement is not allowed for logical file members:
 That are based on more than one physical file
 That contain select or omit logic

OPEN Statement - Format 3 - TRANSACTION
> **IBM Extension**
OPEN Statement - Format 3 - TRANSACTION

OPEN I-O  file-name-3

The OPEN statement can cause a program device to be implicitly acquired for a TRANSACTION file. For a
further discussion about the acquiring of program devices, see the "ACQUIRE Statement" on page 284.
> **End of IBM Extension**
> **IBM Extension**

```cobol

```cobol

```cobol
       Special Considerations for Device Type DATABASE

         The file may be placed under commitment control. See "Commitment Control" in the IBM Rational
         Development Studio for i: ILE COBOL Programmer's Guide for more information.
         If the file contains null-capable fields, and ALWNULL was not specified on the ASSIGN clause for the file, a
         file status of 0P is set, and only the records that do not contain null fields may be processed. Otherwise, if
         ALWNULL was specified for a null-capable file, null fields can be processed, and file status 0P is not set.
```

```

```

> **End of IBM Extension**
OUTPUT Phrase (Sequential Files)

The file is opened to allow only output operations. When the file is successfully opened, it contains no
records.
Under OPTION(*NOBLK), the compiler generates code to block output records and unblock input records
if the following conditions are satisfied:
 The file access is sequential.
 The organization of the file is sequential and the file is open only for input or output.
 The file is assigned to DISK, DATABASE, DISKETTE, or TAPEFILE.
The BLOCK CONTAINS clause does not control the blocking factor for any files except tape files.
Device type FORMATFILE and PRINTER can only be opened for output.

Special Considerations for Device Type DISK

If dynamic file creation has been specified, then the OPEN statement will create the file if it is not already
available.
> **IBM Extension**
Special Considerations for Device Types DISK, DATABASE, and FORMATFILE

Only a physical file is cleared when opened for OUTPUT. When the file is successfully opened, it contains
no records. If an attempt is made to open a logical file for OUTPUT, the file is opened but no records are
deleted. The file is treated as though the EXTEND phrase had been specified. To clear a logical file, all the
members on which the logical file is based should be cleared.
> **End of IBM Extension**
```cobol

```cobol

```cobol
                                                                                                               Procedure Division 369
       Special Considerations for Device Type DISK

         If dynamic file creation has been specified and the file is an optional file (SELECT OPTIONAL in the
         file-control entry), then the OPEN statement will create the file if it is not already available.

      NO REWIND Phrase (Sequential Files)

         This phrase applies only to device type TAPEFILE.
         The OPEN statement does not reposition the file. The tape must be positioned at the beginning of the
         desired file before processing of the OPEN statement.
         If the concept of reels has no meaning for the storage medium (for example, a direct access device),
         the REVERSED and NO REWIND phrases do not apply. When the phrases are used in this situation, a file
         status of 07 is set.
```

```

```

> **IBM Extension**

```cobol

```cobol

```cobol
         The system keeps track of the current position on the tape and automatically positions the tape to the
         proper place. When processing a multifile tape volume, all CLOSE statements should specify the NO
         REWIND phrase. When the next file on the volume is opened, the system determines which direction the
         tape should be moved to most efficiently get to the desired file.
```

```

```

> **End of IBM Extension**
Under OPTION(*NOBLK), the compiler generates code to block output records and unblock input records
if the following conditions are satisfied:
 The file access is sequential.
 The organization of the file is indexed and the file is open only for input or output; or the organization of

  the file is relative, and the file is open only for input.
 The file is assigned to DISK or DATABASE
 No START statements are specified for the file.
The BLOCK CONTAINS clause does not control the blocking factor.
START statements are allowed if you specify both OPTION(*BLK) and the BLOCK CONTAINS clause. The
BLOCK CONTAINS clause controls the blocking factor for all files.

Special Considerations for Dynamic Access Mode
> **IBM Extension**
The first record to be made available to the program can be specified at run time by using the POSITION
parameter on the OVRDBF CL command. See the IBM Rational Development Studio for i: ILE COBOL
Programmer's Guide for more information on this command.
> **End of IBM Extension**
Special Considerations for Relative Files--Device Type DISK

If dynamic file creation has been specified, then the OPEN statement will create the file if it is not already
available.

Special Considerations for Indexed Files--Sequential Access

Under OPTION(*NOBLK), the compiler generates code to block output records and unblock input records
if the following conditions are satisfied:
 The file access is sequential.
 The organization of the file is indexed and the file is open only for input or output.
 The file is assigned to DISK or DATABASE
 No START statements are specified for the file.


```cobol

```cobol

```cobol
                                                                                                               Procedure Division 371
```

```

```

The BLOCK CONTAINS clause does not control the blocking factor.
If you specify both OPTION(*BLK) and the BLOCK CONTAINS clause, the blocking factor applies.

Special Considerations for Indexed Files--Dynamic Access

Under OPTION(*BLK), the BLOCK CONTAINS clause causes the compiler to generate code that blocks
output records and unblocks input records if the following conditions are satisfied:
 The file access is dynamic.
 The organization of the file is indexed and the file is open only for input or output.
 The file is assigned to DISK or DATABASE.
If the BLOCK CONTAINS clause specifies a record size of zero, the system default blocking factor applies.

I-O Phrase (Indexed and Relative Files)

The file is opened for both input and output operations. The file position indicator is set to the first record
in the file. If no records exist in the file, the file position indicator is set so that processing of the first
sequential READ statement results in an AT END condition.

Special Considerations for Relative Files--Device Type DISK

If dynamic file creation has been specified and the file is an optional file (SELECT OPTIONAL in the
file-control entry), then the OPEN statement will create the file if it is not already available.
> **IBM Extension**
Special Considerations for Sequential or Dynamic Access Modes

The first record to be made available to the program can be specified at run time by using the POSITION
parameter on the OVRDBF CL command. See the IBM Rational Development Studio for i: ILE COBOL
Programmer's Guide for more information on this command.
> **End of IBM Extension**
When control passes to the sequence of procedures by means other than a PERFORM statement, control
passes through the exit point to the next executable statement, as if no PERFORM statement referred to
these procedures.

PERFORM with TIMES Phrase

The procedure(s) referred to in the TIMES phrase PERFORM statement are executed the number of times
specified by the value in identifier-1 or integer-1. Control then passes to the next executable statement
following the PERFORM statement.

PERFORM Statement - Format 2


```cobol

```cobol

```cobol
     PERFORM
```

```

```

procedure-name-1                                                               phrase 1


```cobol

```cobol

```cobol
                                       THROUGH               procedure-name-2

                                       THRU

                             phrase 1  imperative-statement  END-PERFORM
                         TIMES
```

```

```

phrase-1


```cobol

```cobol

```cobol
           identifier-1
            integer-1
```

```

```

identifier-1

```cobol

```cobol

```cobol
     Must be an integer item.

     If identifier-1 is zero or a negative number at the time the PERFORM statement is initiated, control
     passes to the statement following the PERFORM statement.

     After the PERFORM statement has been initiated, any change to identifier-1 has no effect in varying
     the number of times the procedures are initiated.

                                                                               Procedure Division 375
```

```

```

PERFORM with UNTIL Phrase

In the UNTIL phrase format, the procedure(s) referred to are performed until the condition specified by
the UNTIL phrase is true. Control is then passed to the next executable statement following the PERFORM
statement.

PERFORM Statement - Format 3


```cobol

```cobol

```cobol
     PERFORM

          procedure-name-1                                                        phrase 2
                                phrase 2
                                          THROUGH               procedure-name-2

                                                  THRU

                                          imperative-statement    END-PERFORM
```

```

```

phrase 2                                                UNTIL condition-1


```cobol

```cobol

```cobol
                WITH  TEST                BEFORE
                                           AFTER
```

```

```

condition-1

```cobol

```cobol

```cobol
     May be any condition described under "Conditional Expressions" on page 233. If the condition is true
     at the time the PERFORM statement is initiated, the specified procedure(s) are not executed.

     Any subscripting, reference modifier, or function associated with the operands specified in
     condition-1 is evaluated each time the condition is tested.
```

```

```

If the TEST BEFORE phrase is specified or assumed, the condition is tested before any statements are
executed (corresponds to DO WHILE).

If the TEST AFTER phrase is specified, the statements to be performed are executed at least once before
the condition is tested (corresponds to DO UNTIL).

In either case, if the condition is true, control is transferred to the next executable statement following the
end of the PERFORM statement. If neither the TEST BEFORE nor the TEST AFTER phrase is specified, the
TEST BEFORE phrase is assumed.

PERFORM with VARYING Phrase

The VARYING phrase increases or decreases the value of one or more identifiers or index-names,
according to certain rules. (See "Varying Phrase Rules" on page 383.)
The Format 4 VARYING phrase PERFORM statement can serially search an entire 7-dimensional table.
PERFORM Statement - Format 4


```cobol

```cobol

```cobol
     PERFORM

          procedure-name-1                                                        phrase 3

                                          THROUGH               procedure-name-2

                                                  THRU

                      phrase 3            imperative-statement-1  END-PERFORM
```

```

```

phrase 3


```cobol

```cobol

```cobol
                                                          VARYING    identifier-2    FROM
                                                                   index-name-1
                  TEST            BEFORE
                                   AFTER                           condition-1
            WITH

              identifier-3        BY        identifier-4  UNTIL
            index-name-2
                                            literal-2
                literal-1
```

```

```

phrase 4          phrase 4            FROM    identifier-6         BY  identifier-7

```cobol

```cobol

```cobol
                                            index-name-4
     AFTER          identifier-5
                  index-name-3                  literal-3
                                                                       literal-4
```

```

```

UNTIL condition-2

condition-1, condition-2

```cobol

```cobol

```cobol
     May be any condition described under "Conditional Expressions" on page 233. If the condition is true
     at the time the PERFORM statement is initiated, the specified procedure(s) are not executed.

     After the condition(s) specified in the UNTIL phrase are satisfied, control is passed to the next
     executable statement following the PERFORM statement.

     If any of the operands specified in condition-1 or condition-2 is subscripted, reference modified,
     or is a function-identifier, the subscript, reference-modifier, or function is evaluated each time the
     condition is tested.
```

```

```

> **IBM Extension**
Floating-point data items and literals can be used anywhere a numeric data item or literal can be
specified.
> **End of IBM Extension**
```cobol

```cobol

```cobol
      Sequential Access Mode

         Format 1 must be used for all files in sequential access mode.
         Execution of a Format 1 READ statement retrieves the next record from the file. The next record accessed
         is determined by the file organization.

      Dynamic Access Mode

         For files with indexed or relative organization, dynamic access mode may be specified in the FILE-
         CONTROL entry. In dynamic access mode, either sequential or random record retrieval can be used,
         depending on the format used.
         Format 2 with the NEXT phrase must be specified for sequential retrieval. All other rules for sequential
         access apply.
         Format 3 must be specified for random retrieval. All other rules for random access apply.

      Random Access Mode

         Format 3 must be specified for indexed and relative files in random access mode, and also for files in the
         dynamic access mode when record retrieval is random.
         Execution of the READ statement depends on the file organization, as explained in following sections.
```

```

```

READ Statement - Format 1 - Sequential Retrieval/Sequential Access

READ - Format 1 - Sequential Retrieval/Access

READ file-name


```cobol

```cobol

```cobol
                                           NEXT       RECORD                 INTO identifier-1

                                           NO LOCK 1
```

```

```

WITH

FORMAT 1                                              identifier-2

```cobol

```cobol

```cobol
                          IS                            literal-1
```

```

```

NULL-KEY-MAP 1                                        identifier-5

```cobol

```cobol

```cobol
                                    IS
```

```

```

NULL-MAP 1                                            identifier-6

```cobol

```cobol

```cobol
                             IS

               END imperative-statement-1
```

```

```

AT


```cobol

```cobol

```cobol
                     NOT                         END imperative-statement-2  END-READ
                                       AT
```

```

```

Notes:

```cobol

```cobol

```cobol
    1 IBM Extension.

                                                                                                Procedure Division 385
```

```

```

READ Statement - Format 2 - Sequential Retrieval/Dynamic Access

READ - Format 2 - Sequential Ret./Dynamic Access

READ file-name                               NEXT

```cobol

```cobol

```cobol
                                           FIRST 1
                                            LAST 1    RECORD           INTO identifier-1
                                           PRIOR 1

                                           NO LOCK 1
```

```

```

WITH

FORMAT 1                                              identifier-2

```cobol

```cobol

```cobol
                          IS                            literal-1
```

```

```

NULL-KEY-MAP 1                                        identifier-5

```cobol

```cobol

```cobol
                                    IS
```

```

```

NULL-MAP 1                                            identifier-6

```cobol

```cobol

```cobol
                             IS

               END imperative-statement-1
```

```

```

AT


```cobol

```cobol

```cobol
                     NOT                   END imperative-statement-2  END-READ
                                       AT
```

```

```

Notes:

```cobol

```cobol

```cobol
    1 IBM Extension
```

```

```

READ Statement - Format 3 - Random Retrieval

READ Statement - Format 3 - Random Retrieval

READ file-name


```cobol

```cobol

```cobol
                     RECORD             INTO identifier-1

                     NO LOCK 1          KEY                            data-name-1
                                                         IS
```

```

```

WITH

FORMAT 1                                identifier-2

```cobol

```cobol

```cobol
                          IS              literal-1
```

```

```

NULL-KEY-MAP 1                          identifier-5

```cobol

```cobol

```cobol
                                    IS
```

```

```

NULL-MAP 1                              identifier-6

```cobol

```cobol

```cobol
                             IS
```

```

```

INVALID                                 imperative-statement-1


```cobol

```cobol

```cobol
                     KEY
```

```

```

NOT INVALID                                    imperative-statement-2            END-READ

```cobol

```cobol

```cobol
                              KEY
```

```

```

Notes:

```cobol

```cobol

```cobol
    1 IBM Extension
```

```

```

file-name

```cobol

```cobol

```cobol
     File-name must be defined in a Data Division FD entry, and must not name a sort or merge file.
```

```

```

RECORD

```cobol

```cobol

```cobol
     The next record in the sequence of records.
```

```

```

KEY IS data-name-1

```cobol

```cobol

```cobol
     This phrase is specified only for indexed files. Data-name-1 can be qualified; it cannot be subscripted.
     Data-name-1 must identify a record key associated with file-name.
```

```

```

> **IBM Extension**
Data-name-1 can be defined as a DBCS data-item. When the RECORD KEY clause specifies a DBCS
data-item, a KEY specified on the READ statement must be a DBCS data-item.
> **End of IBM Extension**
> **IBM Extension**

```cobol

```cobol

```cobol
         NO LOCK Phrase
              The NO LOCK phrase prevents the READ operation from obtaining record locks on files that you open
              in I-O (update) mode. In addition, a READ operation bearing the NO LOCK phrase will be successful
              even if the record that is to be made available has been locked by another job. A READ statement
              bearing this phrase releases records that have been locked by a previous READ operation.

              If the DUPLICATES phrase is specified for the file, a record that is read by a statement with the NO
              LOCK phrase cannot be processed by a DELETE or REWRITE statement.

              If you use the NO LOCK phrase for a file that is not open in I-O mode, you will receive an error
              message at compilation time.

              For information about file and record locking, see the IBM Rational Development Studio for i: ILE
              COBOL Programmer's Guide.

         FORMAT Phrase
              The FORMAT phrase applies only when the READ statement is performed against an indexed file for
              which the ASSIGN specified DATABASE as the file device type.

       The value specified in the FORMAT phrase contains the name of the record format to use for this I-O
       operation. The system uses this to specify or select which record format to operate on.

       Identifier-2, if specified, must be an alphanumeric data item of 10 characters or less.

       Literal-1, if specified, must be an uppercase character-string of 10 characters or less.

       If the FORMAT phrase is not specified, the first format defined is used when accessing indexed files in
       random access mode.

       A value of all blanks is treated as though the FORMAT phrase were not specified. If the value is not
       valid for the file, a FILE STATUS of 9K is returned and a USE procedure is invoked, if applicable for the
       file.

       When the file is read in sequential access mode, the next record in the keyed sequence access path
       that has the requested format is made available. If omitted, the next record in the keyed sequence
       access path is made available.

       When the file is read in random access mode, the key as defined for the specified format is used to
       get a record of that format. If a record of that format is not found, an INVALID KEY condition is raised.
       This occurs even when there are records that have the defined key, but that have a different record
       format.

       If the format is omitted, the common key for the file is used to get the first record of any format
       that has that common key value. The common key for a file consists of the key fields common to all
       formats of a file for records residing on the database. The common key for a file is the leftmost key
       fields that are common across all record formats in the file. The common key is built from the data in
       the record description area using the first record format defined in the program for the file.

       When the file is read in dynamic access mode, the next record made available is determined as
       follows:

       Record             FORMAT Phrase

               Specified                                     Omitted
```

```

```

NEXT           The next record in the keyed sequence         The next record in the keyed sequence

```cobol

```cobol

```cobol
               access path having the specified format is    access path is made available regardless of
               made available.                               its format.
```

```

```

PRIOR          The record in the keyed sequence access       The record in the keyed sequence access

```cobol

```cobol

```cobol
               path preceding the record identified by the   path preceding the record identified by the
               file position indicator having the specified  file position indicator is made available
               format is made available.                     regardless of its format.
```

```

```

FIRST          The first record in the keyed sequence        The first record in the keyed sequence

```cobol

```cobol

```cobol
               access path having the specified format is    access path is made available regardless of
               made available.                               its format.
```

```

```

LAST           The last record in the keyed sequence         The last record in the keyed sequence

```cobol

```cobol

```cobol
               access path having the specified format is    access path is made available regardless of
               made available.                               its format.

                                                             Procedure Division 389
         Record                          FORMAT Phrase
```

```

```

None of the above

```cobol

```cobol

```cobol
                   Specified                                    Omitted

                   The key as defined for the specified format  The common key for the file is used to get
                   is used to get a record of that format.      the first record of any format that has that
                   If a record of that format is not found,     common key value. The common key for a
                   an INVALID KEY condition is raised. This     file consists of the key fields common to
                   occurs even when there are records that      all formats of a file for records residing on
                   have the defined key, but that have a        the database. The common key for a file
                   different record format.                     consists of the leftmost key fields that are
                                                                common across all record formats in the
                                                                file. The common key is built from the data
                                                                in the record description area using the
                                                                first record format defined in the program
                                                                for the file.
```

```

```

NULL-KEY-MAP IS Phrase

```cobol

```cobol

```cobol
     The NULL-KEY-MAP IS phrase indicates the value of the identifier, which corresponds to the null-byte
     map value supplied by data management for the key of the record to be processed. The identifier can
     be subscripted or reference modified.

     The phrase can only be specified for an indexed file for which the ASSIGN clause specified DATABASE
     as the device type, and the ALWNULL attribute.

     If the file has alternate keys, identifier-5 is associated with the null key map of the current key of
     reference.

     For more information about using null-capable fields, refer to the IBM Rational Development Studio for
     i: ILE COBOL Programmer's Guide.
```

```

```

NULL-MAP IS Phrase

```cobol

```cobol

```cobol
     The NULL-MAP IS phrase indicates the value of the identifier, which corresponds to the null-byte map
     value supplied by data management for the record to be processed. The identifier can be subscripted
     or reference modified.

     This phrase can be specified for any file for which the ASSIGN clause specified DATABASE as the
     device type, and the ALWNULL attribute.

     For more information about using null-capable fields, refer to the IBM Rational Development Studio for
     i: ILE COBOL Programmer's Guide.
```

```

```

> **End of IBM Extension**
```cobol

```cobol

```cobol
         END-READ Phrase
              This explicit scope terminator serves to delimit the scope of the READ statement. END-READ permits
              a conditional READ statement to be nested in another conditional statement. END-READ may also be
              used with an imperative READ statement.

              For more information, see "Delimited Scope Statements" on page 252.

      Sequential Files

         Sequential files can be read from the following device types:

          TAPEFILE
          DISKETTE
          DISK
          DATABASE

         Sequential files can only be read in sequential access mode.

         The record that is made available by the READ statement is determined as follows:

          If the file position indicator was set by the processing of an OPEN statement, the record pointed to is
           made available.

          If the file position indicator was set by the processing of a previous READ statement, the pointer is
           updated to point to the next existing record in the file. That record is then made available.
```

```

```

If SELECT OPTIONAL is specified in the file-control entry for this file and the file is not available when this
program runs, processing of the first READ statement causes an AT END condition. Since the file is not
available, the standard system end-of-file processing is not done when the file is closed.

 Special Considerations for Device Types TAPEFILE and DISKETTE

Special Considerations for Device Types TAPEFILE and DISKETTE

If end of volume is recognized during processing of a READ statement and logical end of file has not been
reached, the following actions are taken in the order listed:

1. The standard ending volume label procedure is processed.
2. A volume switch occurs.
3. The standard beginning volume label procedure is run.
4. The first data record of the next volume is made available.

The program receives no indication that the above actions occurred during the read operation.

Relative Files

Relative files can be read from the following device types:

 DISK
 DATABASE

Relative files can be read in sequential, random, or dynamic access modes.

When a relative file is read in sequential access mode, the record that is made available by the READ
statement is determined as follows:

 If the file position indicator was set by the processing of a START or OPEN statement, the record pointed
  to is made available if it is still accessible through the path indicated by the file position indicator. If the
  record is no longer accessible (due, for example, to deletion of the record), the current record pointer is
  updated to indicate the next existing record in the file. That record is then made available.

 If the file position indicator was set by the processing of a previous READ statement, the file position
  indicator is updated to point to the next existing record in the file. That record is then made available.

If the RELATIVE KEY phrase is specified for this file, READ statement processing updates the RELATIVE
KEY data item to indicate the relative record number of the record being made available.

When a relative file is read in random access mode, the record with the relative record number contained
in the RELATIVE KEY data item is made available. If the file does not contain such a record, the INVALID
KEY condition exists, and READ statement processing is unsuccessful.

Indexed Files

Indexed files can be read from the following device types:

 DISK
 DATABASE

Indexed files can be read in sequential, random, or dynamic access modes.

When an indexed file is read in sequential access mode, the record made available by the READ
statement is determined as follows:

 If the file position indicator was set by the processing of a START or OPEN statement, the record pointed
  to is made available if it is still accessible through the path indicated by the current record pointer. If the
  record is no longer accessible (due, for example, to deletion of the record), the file position indicator is
  updated to indicate the next existing record in the file. That record is then made available.

 If the file position indicator was set by the processing of a previous READ statement, the file position
  indicator is updated to point to the next existing record in the file. That record is then made available.


```cobol

```cobol

```cobol
                                                                                                               Procedure Division 393
```

```

```

> **IBM Extension**

```cobol

```cobol

```cobol
           For a file that allows duplicate keys (the DUPLICATES phrase is specified in the file-control entry), the
           records with duplicate key values are made available in the order specified when the file was created.
           The system options are first-in first-out (FIFO), last-in first-out (LIFO), and no specific sequence (if
           neither LIFO not FIFO is specified).
```

```

```

> **End of IBM Extension**
```cobol

```cobol

```cobol
      Multiple Record Processing

         If more than one record description entry is associated with file-name-1, these records automatically
         share the same storage area; that is, they are implicitly redefined. After a READ statement is executed,
         only those data items within the range of the current record are replaced; data items stored beyond that
         range are undefined. Figure 22 on page 395 illustrates this concept. If the range of the current record
         exceeds the record description entries for file-name, the record is truncated on the right to the maximum
         size. In either of these cases, the READ statement is successful and an I-O status is set indicating a record
         length conflict has occurred.
```

```

```

The FD entry is:
FD INPUT-FILE LABEL RECORDS OMITTED.
01 RECORD-1 PICTURE X(30).
01 RECORD-2 PICTURE X(20).

Contents of input area when READ statement is executed:

```cobol

```cobol

```cobol
        ABCDEFGHIJKLMNOPQRSTUVWXYZ1234
```

```

```

Contents of record being read in (RECORD-2):

```cobol

```cobol

```cobol
        01234567890123456789
```

```

```

Contents of input area after READ is executed:

```cobol

```cobol

```cobol
        01234567890123456789??????????
                   (these characters in input area undefined)
```

```

```

Figure 22. READ Statement with Multiple Record Description

Multivolume Files

If end-of-volume is recognized during execution of a READ statement, and logical end-of-file has not been
reached, the following actions are taken:
 The system-defined ending volume label procedure
 A volume switch
 The system-defined beginning volume label procedure
 The first data record of the next volume is made available.
> **IBM Extension**
Transaction Files

The READ statement makes a record from a device available, using a named format. If the format is a
subfile, the READ statement makes a specified record available from that subfile.


```cobol

```cobol

```cobol
                                                                                                               Procedure Division 395
```

```

```

READ Statement - Format 4 - Transaction (Nonsubfile)

READ Statement - Format 4 - Transaction (Nonsubfile)

READ file-name


```cobol

```cobol

```cobol
                    RECORD               INTO identifier-1
```

```

```

FORMAT                                   identifier-2

```cobol

```cobol

```cobol
                        IS                 literal-1
```

```

```

TERMINAL                                 identifier-3

```cobol

```cobol

```cobol
                           IS              literal-2
```

```

```

INDICATOR                                                 identifier-4
INDICATORS                                IS

```cobol

```cobol

```cobol
                                         ARE
    INDIC
```

```

```

NO DATA imperative-statement-1


```cobol

```cobol

```cobol
               END imperative-statement-2
```

```

```

AT

NOT                            END imperative-statement-3               END-READ


```cobol

```cobol

```cobol
                AT
```

```

```

Format 4 is used only to read a format that is not a subfile record. The RELATIVE KEY data item, if
specified in the FILE-CONTROL entry, is not used. The Format 4 READ statement is not valid for a subfile
record; however, a Format 4 READ statement for the subfile control record format must be used to put
those subfile records that were updated on a display into the subfile.

If the data is available, it is returned in the record area. The names of the record format and the program
device are returned in the I-O-FEEDBACK area and in the CONTROL-AREA.

The READ statement is valid only when there are acquired devices for the file. If a READ is executed and
there are no acquired devices, the file status is set to 92 (logic error).

The manner in which the Format 4 READ statement functions depends on whether:

 The READ is for a single device file or a multiple device file

 A specific program device has been requested through the TERMINAL phrase

 A specific record format has been requested through the FORMAT phrase

 The NO DATA phrase has been specified

In the following discussions, references to "data available or returned" include the situation where only
the response indicators are set. This is so even when a separate indicator area is used and the indicators
are not returned in the record area for the file.

The following chart shows the possible combinations of phrases, and the function performed for a single
device file or a multiple device file. For example, if TERMINAL is N, FORMAT is N, and NO DATA is N, then
the single device is D and multiple device is A.

Checked at Compilation   Phrase           Y=Yes N=No
Determined at Execution

```cobol

```cobol

```cobol
                         TERMINAL3        N N N N Y Y Y Y
                         FORMAT3          N N Y Y N N Y Y
                         NO DATA          N Y N Y N Y N Y

                         Single Device    D C D B D C D B
                         Multiple Device  A A D B D C D B
```

```

```

Codes A through D are explained below.


```cobol

```cobol

```cobol
     Code A-Read From Invited Program Device (Multiple Device Files only)

     This type of READ receives data from the first invited program device that has data available. An invited
     program device is a workstation or communications device (such as APPC, SNUF, BSCEL, Asynchronous
     Communications) that has been invited to send input. Inviting is done by writing to the program device
     with a format that has the DDS keyword INVITE specified. Once an invited program device is actually read
     from, it is no longer invited. That program device will not be used for input by another READ statement
     unless re-invited, or unless a READ is directed to it specifying the TERMINAL phrase or FORMAT phrase.

     The record format returned from the program device is determined by the system. For information
     on how this is determined for work stations, refer to the File Systems and Management section of
     the Database and File Systems category in the IBM i Information Center at this Web site - http://
     www.ibm.com/systems/i/infocenter/. For communications devices, see the ICF Programming manual for
     more information on format selection processing for an ICF file.

     This READ can complete without returning any data in the following cases:

      1. There are no invited devices and the timer function is not in effect. (This is the AT END condition.)
      2. A controlled cancellation of the job occurs. This results in a file status value of 0A and a major-minor

         return code value of 0309.
      3. The NO DATA phrase is omitted and the specified wait time expires. This results in a file status value

         of 00 and a major-minor return code value of 0310. The specified wait time is the value entered on the
         WAITRCD parameter for the file or the time interval specified on the timer function.
      4. The NO DATA phrase is specified and there is no data immediately available when the READ is
         executed.

     If data is available, it is returned in the record area. The record format is returned in the I-O-FEEDBACK
     area and in the CONTROL-AREA. For more information about "reading from invited program devices," see
     the Application Display Programming manual for display stations, and the ICF Programming manual for
     communications devices.

     Code B-Read From One Program Device (Invalid combination)

     A compilation time message is issued and the NO DATA phrase is ignored. See the table entry for the
     same combination of phrases with the NO DATA phrase omitted.

     Code C-Read From One Program Device (with NO DATA phrase)

     This function of the READ statement never causes program execution to stop and wait until data is
     available. Either the data is immediately available or the NO DATA imperative statement is executed.

     This READ function can be used to periodically check if data is available from a particular program device
     (either the default program device or one specified by the TERMINAL phrase). This checking for data is
     done in the following manner:

      1. The program device is determined as follows:
```

```

```

3 If the phrase is specified and the data item or literal is blank, the phrase is treated at execution time as if it
   were not specified.


```cobol

```cobol

```cobol
                                                                                                                    Procedure Division 397
              a. If the TERMINAL phrase was omitted or contains blanks, the default program device is used. The
                 default program device is the one used by the last attempted READ, WRITE, REWRITE, ACQUIRE,
                 or DROP statement. If none of the above I-O operations were previously executed, the default
                 program device is the first program device acquired.

              b. If the TERMINAL phrase was specified, the indicated program device is used.
         2. A check is done to determine if data is available and if the program device is invited.
         3. If data is available, that data is returned in the record area and the program device is no longer invited.

             If no data is immediately available, the NO DATA imperative statement is executed and the program
             device remains invited.
         4. If the program device is not invited, the AT END condition exists and the file status is set to 10.

         Code D-Read From One Program Device (without NO DATA Phrase)

         This READ always waits for data to be made available. Even if the job receives a controlled cancellation, or
         a WAITRCD time is specified for the file, the program will never regain control from the READ statement.
         This READ operation is performed in the following manner:

         1. The program device is determined as follows:

              a. If the TERMINAL phrase is omitted or contains a blank value, the default program device is used.
                 The default program device is the program device used by the last attempted READ, WRITE,
                 REWRITE, ACQUIRE, DROP or ACCEPT (Attribute Data) statement. If none of these operations has
                 been done, the program device implicitly acquired when the file was opened is used. If there are no
                 acquired devices, the AT END condition exists.

              b. If the TERMINAL phrase is specified, the indicated program device is used.
         2. The record format is determined as follows:

              a. If the FORMAT phrase is omitted or contains blanks, the record format returned is determined
                 by the system. For information on how the record format is determined for workstation devices,
                 refer to the ICF Programming book. For information about how the record format is determined
                 for communications devices, see the section on the FMTSLT parameter for the ADDICFDEVE and
                 OVRICFDEVE commands in the ICF Programming book.

              b. If the FORMAT phrase is specified, the indicated record format is returned. If the data available
                 does not match the requested record format, a file status of 9K is set.

         3. Program execution stops until data becomes available. The data is returned in the record area after the
             READ statement is executed. If the program device was previously invited, it will no longer be invited
             after this READ statement.

         INTO Phrase
              The INTO phrase cannot be specified unless:

               All records associated with the file and the data item specified in the INTO phrase are group items
                or elementary alphanumeric items.

                OR
               Only one record description is subordinate to the file description entry.

         KEY IS Phrase
              The KEY IS phrase may be specified only for indexed files. Data-name must identify a record key
              associated with file-name-1. Data-name-1 may be qualified; it may not be subscripted.

              Note: The KEY IS phrase is syntax checked only and has no effect on the operation of the READ
              statement.

         FORMAT Phrase
              Literal-1 or identifier-2 specifies the name of the record format to be read. Literal-1, if specified, must
              be nonnumeric, uppercase, and 10 characters or less in length. Identifier-2, if specified, must refer to
              an alphanumeric data item, 10 characters or less in length. If identifier-2 contains blanks, the READ
              statement is executed as if the FORMAT phrase were omitted.
```

```

```

NO DATA Phrase

```cobol

```cobol

```cobol
     When the NO DATA phrase is specified, the READ statement will determine whether data is
     immediately available. If data is available, the data is returned in the record area. If no data is
     immediately available, imperative-statement-1 is executed. The NO DATA phrase prevents the READ
     statement from waiting for data to become available.
```

```

```

TERMINAL Phrase

```cobol

```cobol

```cobol
     Literal-2 or identifier-3 specifies the program device name. Literal-2, if specified, must be nonnumeric
     and 10 characters or less in length. Identifier-3, if specified, must refer to an alphanumeric data
     item, 10 characters or less in length. The program device must have been acquired before the READ
     statement is executed. If identifier-3 contains blanks, the READ statement is executed as if the
     TERMINAL phrase was omitted. For a single device file, the TERMINAL phrase can be omitted. The
     program device is assumed to be that single device.
     If the TERMINAL phrase is omitted for a READ of a Transaction file that has acquired multiple program
     devices, the default program device is used.
```

```

```

INDICATOR Phrase, INDICATORS Phrase, INDIC Phrase

```cobol

```cobol

```cobol
     Specifies which indicators are to be read when a data record is read. Indicators can be used to pass
     information about the data record and how it was entered into the program.
     Identifier-4 must be either an elementary Boolean data item specified without the OCCURS clause or
     a group item that has elementary Boolean data items subordinate to it.
     For detailed information on the INDICATORS phrase, refer to Using Indicators with Transaction Files in
     the IBM Rational Development Studio for i: ILE COBOL Programmer's Guide.
```

```

```

AT END Phrase

```cobol

```cobol

```cobol
     The AT END phrase serves to explicitly delimit the scope of the statement. Imperative-statement-2
     is executed when the AT END condition is detected. The AT END condition occurs when there are no
     invited program devices and the timer function is not in effect.
     The AT END phrase should be specified when no applicable USE procedure is specified for the
     file-name. If the AT END phrase and a USE procedure are both specified for a file, and the AT END
     condition arises, control transfers to the AT END imperative statement and the USE procedure is not
     run.
```

```

```

NOT AT END Phrase

```cobol

```cobol

```cobol
     This phrase allows you to specify procedures that will be performed when the AT END condition does
     not exist for the statement that is used.
```

```

```

END-READ Phrase

```cobol

```cobol

```cobol
     This explicit scope terminator serves to delimit the scope of the READ statement. END-READ permits
     a conditional READ statement to be nested in another conditional statement. END-READ may also be
     used with an imperative READ statement.
     For more information, see "Delimited Scope Statements" on page 252.
```

```

```

READ Statement - Format 5 - Transaction (Subfile)


```cobol

```cobol

```cobol
                                                                                                               Procedure Division 399
```

```

```

READ - Format 5a - Transaction (Subfile Sequential)

READ SUBFILE file-name                   MODIFIED


```cobol

```cobol

```cobol
                               NEXT                                     RECORD
```

```

```

INTO identifier-1                        FORMAT                         identifier-2

```cobol

```cobol

```cobol
                                                                 IS       literal-1
```

```

```

TERMINAL                                 identifier-3

```cobol

```cobol

```cobol
                           IS              literal-2
```

```

```

INDICATOR                                                 identifier-4
INDICATORS                                IS

```cobol

```cobol

```cobol
                                         ARE
    INDIC

               END imperative-statement-3
```

```

```

AT

NOT                            END imperative-statement-4                       END-READ


```cobol

```cobol

```cobol
     AT
```

```

```

Format 5a is used to read a format that is a subfile record, in sequential access mode. The NEXT
MODIFIED phrase must be specified to access subfile records sequentially. The AT END phrase can only
be specified with the NEXT MODIFIED phrase.

READ - Format 5b - Transaction (Subfile Random)

READ SUBFILE file-name


```cobol

```cobol

```cobol
                               RECORD            INTO                   identifier-1
```

```

```

FORMAT                         identifier-2

```cobol

```cobol

```cobol
                        IS       literal-1
```

```

```

TERMINAL                       identifier-3

```cobol

```cobol

```cobol
                           IS    literal-2
```

```

```

INDICATOR                                       identifier-4
INDICATORS                      IS

```cobol

```cobol

```cobol
                               ARE
    INDIC
```

```

```

INVALID                        imperative-statement-1


```cobol

```cobol

```cobol
             KEY
```

```

```

NOT INVALID                                     imperative-statement-2                END-READ

```cobol

```cobol

```cobol
                               KEY
```

```

```

Format 5b is used to read a format that is a subfile record, in random access mode. The INVALID KEY
phrase can only be used for random access of subfile records. The NEXT MODIFIED phrase must not be
used to randomly access subfile records.

Format 5a or 5b cannot be used for communications devices. If the subfile format of the READ statement
is used for a communications device, the READ fails and a file status of 90 is set.

NEXT MODIFIED Phrase

```cobol

```cobol

```cobol
     When NEXT MODIFIED is not specified, the data record made available is the record in the subfile with
     a relative record number that corresponds to the value of the RELATIVE KEY data item.

     When the NEXT MODIFIED phrase is not specified, and if the RELATIVE KEY data item contains a
     value other than the relative record number of a record in the subfile, the INVALID KEY condition
     exists and the execution of the READ statement is unsuccessful.

     When the NEXT MODIFIED phrase is specified, the record made available is the first record in the
     subfile that has been modified (has the Modified Data Tag on).

     The search for the next modified record begins:

      At the beginning of the subfile if:

       - An I-O operation has been performed for the subfile control record.

       - The I-O operation cleared, initialized, or displayed the subfile.

      For all other cases, with the record following the record that was read by a previous read operation.

     The value of the RELATIVE KEY data item is updated to reflect the relative record number of the
     record made available to the program.

     If NEXT MODIFIED is specified and there is no user-modified record in the subfile with a relative
     record number greater than the relative record number contained in the RELATIVE KEY data item, the
     AT END condition exists, the file status is set to 12, and the value of the RELATIVE KEY data item is
     not updated. Imperative-statement-2, or any applicable USE AFTER ERROR/EXCEPTION procedure, is
     then executed.

                                                                                                Procedure Division 401
         FORMAT Phrase
              When a format-name is not specified, the format used is the last record format written to the display
              device that contains input fields, input/output fields, or hidden fields. If no such format exists for the
              display file, the format used is the record format of the last WRITE operation to the display device.

              If the FORMAT phrase is specified, literal-1 or the contents of identifier-2 must specify a format which
              is active for the appropriate program device. The READ statement reads a data record of the specified
              format.

              The FORMAT phrase must always be specified for multiple format files to ensure correct results.

         TERMINAL Phrase
              See Format 4 above for general considerations concerning the TERMINAL phrase.

              For a Format 5a or 5b READ, if the TERMINAL phrase is omitted for a file that has multiple devices
              acquired for it, a record is read from the subfile associated with the default program device.

         INDICATOR Phrase, INDICATORS Phrase, INDIC Phrase
              Specifies which indicators are to be read when a data record is read. Indicators can be used to pass
              information about the data record and how it was entered into the program.

              For detailed information on the INDICATORS phrase, refer to Using Indicators with Transaction Files in
              the IBM Rational Development Studio for i: ILE COBOL Programmer's Guide .

              Identifier-4 must be either an elementary Boolean data item specified without the OCCURS clause or
              a group item that has elementary Boolean data items subordinate to it.

         INVALID KEY Phrase
              If the RELATIVE KEY data item at the time of the execution of the READ statement contains a value
              that does not correspond to a relative record number for the subfile, the INVALID KEY condition exists
              and the execution of the READ statement is unsuccessful.

              The INVALID KEY phrase must be specified if the NEXT MODIFIED phrase is not specified and there is
              no applicable USE procedure specified for the file-name.

              For information about what happens when the invalid key condition occurs, see "INVALID KEY
              Condition" on page 260.

         NOT INVALID KEY Phrase
              This phrase specifies the procedures that will be performed when an invalid key condition does not
              exist for the statement that is used.

         AT END Phrase
              If NEXT MODIFIED is specified and there is no user-modified record in the subfile, the AT END
              condition exists, and the execution of the READ statement is unsuccessful.

              The AT END phrase should be specified when the NEXT MODIFIED phrase is used, and no applicable
              USE procedure is specified for the file-name. If the AT END phrase and a USE procedure are both
              specified for a file, and the AT END condition arises, control transfers to the AT END imperative
              statement and the USE procedure is not executed.

         NOT AT END Phrase
              This phrase allows you to specify procedures that will be performed when the AT END condition does
              not exist for the statement that is used.

         END-READ Phrase
              This explicit scope terminator serves to delimit the scope of the READ statement. END-READ permits
              a conditional READ statement to be nested in another conditional statement. END-READ may also be
              used with an imperative READ statement.

              For more information, see "Delimited Scope Statements" on page 252.
```

```

```

> **End of IBM Extension**
```cobol

```cobol

```cobol
         FROM identifier-1

              Makes the RELEASE statement equivalent to the statements:

                    MOVE identifier-1 to record-name-1
                    RELEASE record-name-1

              Moving takes place according to the rules for the MOVE statement without the CORRESPONDING
              phrase.
              Identifier-1 can be the name of an alphanumeric or DBCS function identifier.
```

```

```

> **IBM Extension**

```cobol

```cobol

```cobol
              Identifier-1 must be a DBCS data item if record-name-1 is a DBCS data item.
```

```

```

> **End of IBM Extension**
```cobol

```cobol

```cobol
         Record-name-1 and identifier-1 must not refer to the same storage area.
         If the RELEASE statement is executed without specifying the SD entry for file-name-1 in a SAME RECORD
         AREA clause, the information in record-name-1 is no longer available.
         If the SD entry is specified in a SAME RECORD AREA clause, record-name-1 is still available as a record of
         the other files named in that clause.
         When FROM identifier-1 is specified, the information is still available in identifier-1.
         When control passes from the INPUT PROCEDURE, the sort file consists of all those records placed in it by
         execution of RELEASE statements.
```

```

```

RETURN Statement


```cobol

```cobol

```cobol
         The RETURN statement transfers records from the final phase of a sort or merge operation to an OUTPUT
         PROCEDURE.

                                                                                                                        Procedure Division 403
```

```

```

The RETURN statement can be used only within the range of an output procedure associated with a SORT
or MERGE statement.

RETURN Statement - Format

RETURN file-name-1                                                       END


```cobol

```cobol

```cobol
                           RECORD        INTO identifier-1  AT
```

```

```

imperative-statement-1


```cobol

```cobol

```cobol
                           NOT               END imperative-statement-2

                                         AT

                     END-RETURN
```

```

```

Within an OUTPUT PROCEDURE, at least one RETURN statement must be specified.

When the RETURN statement is executed, the next record from file-name-1 is made available for
processing by the OUTPUT PROCEDURE.

The record areas associated with file-name-1 and identifier-1 must not be the same storage area.

The record is available in both the record area and the data-item referenced by identifier-1.
file-name-1


```cobol

```cobol

```cobol
     Must be described in a Data Division SD entry.

     If more than one record description is associated with file-name-1, these records automatically share
     the same storage; that is, the area is implicitly redefined. After RETURN statement execution, only
     the contents of the current record are available; if any data items lie beyond the length of the current
     record, their contents are undefined.
```

```

```

INTO identifier-1

```cobol

```cobol

```cobol
     The RETURN INTO statement is equivalent to the statements:

        RETURN file-name-1
        MOVE record-name TO identifier-1
```

```

```

> **IBM Extension**

```cobol

```cobol

```cobol
     Identifier-1 can be a DBCS, floating-point, or date-time data item.
```

```

```

> **End of IBM Extension**
```cobol

```cobol

```cobol
      REWRITE Statement - Format 1

         REWRITE Statement - Format 1

                REWRITE record-name-1
                                                                     FROM identifier-1

        FORMAT 1                                identifier-2
                                  IS              literal-1

        NULL-KEY-MAP 1                          identifier-5
                                            IS

        NULL-MAP 1                              identifier-6
                                     IS

        INVALID                                 imperative-statement-1

                     KEY

        NOT INVALID                                    imperative-statement-2  END-REWRITE
                                      KEY
```

```

```

Notes:


```cobol

```cobol

```cobol
                                                                               Procedure Division 405
             1 IBM Extension

         record-name-1
              The name of a record in the File Section, having the same number of character positions as the record
              being replaced. The name of the record cannot be reference modified.

         identifier-1
              This is the sending item.

         FROM phrase
              This phrase has the following effect:

                    MOVE identifier-1 TO record-name-1.
                    REWRITE record-name-1.

              After successful processing of the REWRITE statement, the current record is no longer available in
              record-name-1, but is still available in identifier-1. Both record-name-1 and identifier-1 cannot refer
              to the same storage area.
```

```

```

> **IBM Extension**

```cobol

```cobol

```cobol
         FORMAT phrase
              This phrase applies when the REWRITE statement is performed against an indexed file for which the
              ASSIGN specified DATABASE as the file device type. It is optional when processing a file that has one
              record format.

              The value specified in the FORMAT phrase contains the name of the record format to use for this I-O
              operation. The system uses this to specify or select which record format to operate on.

              Identifier-2, if specified, must be an alphanumeric data item of 10 characters or less.

              Literal-1, if specified, must be an uppercase character-string of 10 characters or less.

              If the FORMAT phrase is not specified, the first format defined is used when accessing indexed files in
              Random Access Mode.

              A value of all blanks is treated as though the FORMAT phrase were not specified. If the value is not
              valid for the file, a FILE STATUS of 9K is returned and a USE procedure is invoked, if applicable for the
              file.

         NULL-KEY-MAP IS phrase
              Refer to the description supplied for this phrase on page NULL-KEY-MAP IS Phrase.

         NULL-MAP IS phrase
              Refer to the description supplied for this phrase on page NULL-MAP IS Phrase.
```

```

```

> **End of IBM Extension**
```cobol

```cobol

```cobol
       Relative Files

         If the access mode is sequential, the last input/output statement that was executed for the file must
         have been a successful READ statement. The record to be replaced is the record that was retrieved by
         that statement. The INVALID KEY and NOT INVALID KEY phrases must not be specified. An EXCEPTION/
         ERROR procedure may be specified.
         If the access mode is random or dynamic, the record to be replaced is specified by the value in the
         RELATIVE KEY data-item. If the file does not contain such a record, then an INVALID KEY condition exists.
         An INVALID KEY phrase should be specified if no EXCEPTION/ERROR procedure has been defined for the
         file.
         For files with relative organization, the number of characters in record-name-1 can be different from the
         number of character positions in the record being replaced.
```

```

```

> **IBM Extension**

```cobol

```cobol

```cobol
       Record Locking

         A successful READ statement must precede any REWRITE statement for the following file types:
          Files with sequential organization
          Files using squential access mode
          Files with indexed organization and with duplicate keys.
         Such a READ statement must not include the NO LOCK phrase. If an attempt is made to replace a record
         that has been selected by a READ statement, and that record was not locked when it was read, the
         REWRITE statement will be unsuccessful.
```

```

```

> **End of IBM Extension**
> **IBM Extension**
ROLLBACK Statement


```cobol

```cobol

```cobol
         The ROLLBACK statement provides a way to cancel one or more changes to database records when the
         changes should not remain permanent.

         ROLLBACK Statement - Format

                ROLLBACK

         When the ROLLBACK statement is executed, any changes made to files under commitment control since
         the last commitment boundary are removed from the database. Note that when a file is cleared while
         being opened for OUTPUT, execution of a ROLLBACK statement does not restore cleared records to the
         file.

         A commitment boundary is the previous occurrence of a ROLLBACK or COMMIT statement. If no COMMIT
         or ROLLBACK has been issued, the commitment boundary is the first OPEN of a file under commitment
         control. Removal of changes takes place for all files under commitment control and not just for files under
         commitment control in the COBOL program that issues the ROLLBACK.

         Once the ROLLBACK is successfully executed, all record locks held for files under commitment control are
         released and the records become available to other jobs. Commitment control can be scoped at the job
         level or the activation group level. (Commitment control is scoped at the activation group level by default.)

         The ROLLBACK has no effect on files not under commitment control. If a ROLLBACK is executed and there
         are no files under commitment control, the ROLLBACK is ignored.

         A file under commitment control can be opened or closed without affecting the status of changes made
         since the last commitment boundary. A COMMIT must still be issued to make the changes permanent. A
         ROLLBACK, when executed, leaves files in the same open or closed state as before execution.
```

```

```

The ROLLBACK statement does not:

 Modify the I-O-FEEDBACK area for any file
 Set a file status value for any file.

For the ROLLBACK statement, the following considerations apply:

 The ROLLBACK statement sets the file position indicator to its position at the previous commitment
  boundary. This is important to remember if you are doing sequential processing.

 If no COMMIT statement has been issued since the file was opened, the ROLLBACK statement sets the
  file position indicator to its position at the OPEN.

 The file position indicator is undefined after a ROLLBACK if the file is closed with uncommitted changes.

If commitment control is scoped at the job level, an implicit ROLLBACK of uncommitted records is
automatically done for all files under commitment control at the end of every job. Any uncommitted
changes to the database are cancelled.

If commitment control is scoped at the activation group level, an implicit commit occurs when the
activation group ends normally. If the activation group ends abnormally, an implicit ROLLBACK occurs.

For more information on commitment control, see the IBM Rational Development Studio for i: ILE COBOL
Programmer's Guide.
> **End of IBM Extension**
```cobol

```cobol

```cobol
     Identifier-1 must refer to all occurrences within the table element; that is, it must not be subscripted
     or reference modified.

     The Data Division description of identifier-1 must contain an OCCURS clause with the INDEXED BY
     phrase.

     SEARCH statement execution modifies only the value in the index-name associated with identifier-1
     and, if present, of index-name-1 or identifier-2 (see "VARYING Phrase" on page 413). Therefore, to
     search an entire two- to seven-dimensional table, it is necessary to execute a SEARCH statement
     for each dimension. Before each execution, SET statements must be executed to reinitialize the
     associated index-names.
```

```

```

AT END/WHEN Phrases

After imperative-statement-1 or imperative-statement-2 is executed, control passes to the end of
the SEARCH statement, unless imperative-statement-1 or imperative-statement-2 ends with a GO TO
statement.

Condition-1

Condition-1, may be any condition described under "Conditional Expressions" on page 233.
> **IBM Extension**
Condition-1 can include DBCS relations or DBCS condition-name conditions.
> **End of IBM Extension**
> **IBM Extension**

```cobol

```cobol

```cobol
     Identifier-1 can be a DBCS data item if the ASCENDING/DESCENDING KEY is defined as a DBCS data
     item.
```

```

```

> **End of IBM Extension**
```cobol

```cobol

```cobol
     The Data Division description of identifier-1 must contain an OCCURS clause with the INDEXED BY
     option. For Format-2, the Data Division description must also contain the KEY IS phrase in its OCCURS
     clause.
```

```

```

WHEN Phrase

If the WHEN phrase cannot be satisfied for any setting of the index within this range, the search is
unsuccessful.

If the WHEN option can be satisfied, control passes to imperative-statement-2, and the index contains
the value indicating the occurrence that allowed the WHEN condition(s) to be satisfied.
condition-name-1, condition-name-2


```cobol

```cobol

```cobol
     Each condition-name specified must have only a single value, and each must be associated with an
     ASCENDING/DESCENDING KEY identifier for this table element.
```

```

```

data-name-1, data-name-2

```cobol

```cobol

```cobol
     Must specify an ASCENDING/DESCENDING KEY data item in the identifier-1 table element and must
     be indexed by the first identifier-1 index-name, along with other indexes or literals, as required. Each
     data-name may be qualified.
```

```

```

> **IBM Extension**

```cobol

```cobol

```cobol
     Data-name-1 or data-name-2 cannot be a floating-point data item. Data-name-1 or data-name-2 can
     be a date-time data item.
```

```

```

> **End of IBM Extension**
arithmetic-expression-1, arithmetic-expression-2

```cobol

```cobol

```cobol
     May be any of the expressions defined under "Arithmetic Expressions" on page 231, with the
     following restriction: Any identifier in the arithmetic-expression must not be an ASCENDING/
     DESCENDING KEY data item for identifier-1 or an item that is indexed by the first index-name for
     identifier-1.

     When an ASCENDING/DESCENDING KEY data item is specified, explicitly or implicitly, in the WHEN
     phrase, all preceding ASCENDING/DESCENDING KEY data-names for identifier-1 must also be
     specified.
```

```

```

The results of a SEARCH ALL operation are predictable only when:

 The data in the table is ordered according to the ASCENDING/DESCENDING KEY phrase
 The contents of the ASCENDING/DESCENDING keys specified in the WHEN clause provide a unique

  table reference.

Search Statement Considerations

Index data items cannot be used as subscripts, because of the restrictions on direct reference to them.

The use of a direct indexing reference together with a relative indexing reference for the same index-name
allows reference to two different occurrences of a table element for comparison purposes.

When the object of the VARYING option is an index-name for another table element, one Format 1
SEARCH statement steps through two table elements at once.

To ensure correct execution of a SEARCH statement for a variable-length table, make sure the object of
the OCCURS DEPENDING ON clause (data-name-1) contains a value that specifies the current length of
the table.

The scope of a SEARCH statement may be terminated by any of the following:

 An END-SEARCH phrase at the same level of nesting
 A separator period
 An ELSE or END-IF phrase associated with a previous IF statement.

SEARCH Example

The following example searches an inventory table for items that match those from input data. The key is
ITEM-NUMBER.

.. 1 ... ... 2 ... ... 3 ... ... 4 ... ... 5 ... ... 6 ... ... 7

DATA DIVISION.

FILE SECTION.

FD SALES-DATA

BLOCK CONTAINS 1 RECORDS

RECORD CONTAINS 80 CHARACTERS

LABEL RECORDS STANDARD

DATA RECORD IS SALES-REPORTS.

01 SALES-REPORTS                         PIC X(80).

FD PRINTED-REPORT

BLOCK CONTAINS 1 RECORDS

RECORD CONTAINS 132 CHARACTERS

LABEL RECORDS OMITTED

DATA RECORD IS PRINTER-OUTPUT.

01 PRINTER-OUTPUT              PIC X(132).

FD INVENTORY-DATA

BLOCK CONTAINS 1 RECORDS

RECORD CONTAINS 40 CHARACTERS

LABEL RECORDS STANDARD

DATA RECORD IS INVENTORY-RECORD.

01 INVENTORY-RECORD.

03 I-NUMBER                    PIC 9(4).

03 INV-ID                      PIC X(26).

03 I-COST                      PIC 9(8)V99.

WORKING-STORAGE SECTION.

01 EOF-SW             PIC X    VALUE "N".

01 EOF-SW2            PIC X    VALUE "N".

01 SUB1               PIC 99.

01 RECORDS-NOT-FOUND PIC 9(5) VALUE ZEROS.

01 TOTAL-COSTS        PIC 9(10) VALUE ZEROS.

01 HOLD-INPUT-DATA.

03 INVENTORY-NUMBER            PIC 9999.

03 PURCHASE-COST               PIC 9(4)V99.

03 PURCHASE-DATE               PIC 9(6).

03 FILLER                      PIC X(64).

01 PRINTER-SPECS.

03 PRINT-LINE.


```cobol

```cobol

```cobol
         05 OUTPUT-ITEM-NUMBER PIC ZZZ9.

         05 FILLER             PIC X(48) VALUE SPACES.

         05 TOTAL-COSTS-0      PIC $(8).99.
```

```

```

01 PRODUCT-TABLE.

05 INVENTORY-NUMBERS           OCCURS 50 TIMES


```cobol

```cobol

```cobol
                               ASCENDING KEY ITEM-NUMBER

                               INDEXED BY INDEX-1.

            07 ITEM-NUMBER     PIC 9(4).

            07 ITEM-DESCRIPTION PIC X(26).

            07 ITEM-COST       PIC 9(8)V99.
```

```

```

.. 1 ... ... 2 ... ... 3 ... ... 4 ... ... 5 ... ... 6 ... ...7

 PROCEDURE DIVISION.
 100-START-IT.


```cobol

```cobol

```cobol
         OPEN INPUT SALES-DATA INVENTORY-DATA OUTPUT PRINTED-REPORT.
         MOVE HIGH-VALUES TO PRODUCT-TABLE.
         PERFORM READ-INVENTORY-DATA.
```

```

```

 LOAD-TABLE-ROUTINE.

```cobol

```cobol

```cobol
         PERFORM LOAD-IT VARYING SUB1 FROM 1 BY 1 UNTIL SUB1 > 50

                                      OR EOF-SW2 = "Y".
         PERFORM 110-READ-IT.
```

```

```

 200-MAIN-ROUTINE.

```cobol

```cobol

```cobol
         PERFORM PROCESS-DATA UNTIL EOF-SW = "Y".
         MOVE TOTAL-COSTS TO TOTAL-COSTS-0.
         PERFORM WRITE-REPORT THRU WRITE-REPORT-EXIT.
         DISPLAY "RECORDS NOT FOUND - " RECORDS-NOT-FOUND

            UPON MYTUBE.
```

```

```

 STOP RUN.
 PROCESS-DATA.


```cobol

```cobol

```cobol
         SEARCH ALL INVENTORY-NUMBERS
            AT END PERFORM KEY-NOT-FOUND THRU NOT-FOUND-EXIT
            WHEN ITEM-NUMBER (INDEX-1) = INVENTORY-NUMBER
                  MOVE ITEM-NUMBER (INDEX-1) TO OUTPUT-ITEM-NUMBER
                  MOVE ITEM-COST (INDEX-1) TO TOTAL-COSTS-0
                  ADD ITEM-COST (INDEX-1) TO TOTAL-COSTS
                  PERFORM WRITE-REPORT THRU WRITE-REPORT-EXIT.

         PERFORM 110-READ-IT.
```

```

```

 KEY-NOT-FOUND.


```cobol

```cobol

```cobol
         ADD 1 TO RECORDS-NOT-FOUND.
```

```

```

 NOT-FOUND-EXIT.


```cobol

```cobol

```cobol
         EXIT.
```

```

```

 LOAD-IT.


```cobol

```cobol

```cobol
         MOVE INVENTORY-RECORD TO INVENTORY-NUMBERS (SUB1).
         PERFORM READ-INVENTORY-DATA.
```

```

```

 WRITE-REPORT.

```cobol

```cobol

```cobol
         WRITE PRINTER-OUTPUT FROM PRINTER-SPECS.
```

```

```

 WRITE-REPORT-EXIT.

```cobol

```cobol

```cobol
         EXIT.
```

```

```

 READ-INVENTORY-DATA.

```cobol

```cobol

```cobol
         READ INVENTORY-DATA

            AT END MOVE "Y" TO EOF-SW2.
```

```

```

 110-READ-IT.


```cobol

```cobol

```cobol
         READ SALES-DATA INTO HOLD-INPUT-DATA
            AT END MOVE "Y" TO EOF-SW.

                                                                      Procedure Division 417
```

```

```

SET Statement


```cobol

```cobol

```cobol
         The SET statement can be used to:
          Initialize the values of index-names or identifiers used to reference table elements
          Increment or decrement an index-name
          Set the status of an external switch to ON or OFF
          Move data to make conditional variable conditions true
```

```

```

> **IBM Extension**

```cobol

```cobol

```cobol
          Set pointer and procedure-pointer data items and the ADDRESS OF special register
          Set and query the locale categories of the current locale.
```

```

```

> **End of IBM Extension**
```cobol

```cobol

```cobol
      Format 1 - Initializing Index-names, Identifiers

         When Format 1 of the SET statement is executed, the current value of the receiving field is replaced by the
         value of the sending field (with conversion).
         SET Statement - Format 1
```

```

```

SET  index-name-1                        TO  index-name-2


```cobol

```cobol

```cobol
     identifier-1                            identifier-2

                                             integer-1
```

```

```

index-name-1, identifier-1

```cobol

```cobol

```cobol
     Receiving fields.

     Must be either index data items or elementary numeric integer items.
```

```

```

> **IBM Extension**

```cobol

```cobol

```cobol
     Identifier-1 cannot be a floating-point data item.
```

```

```

> **End of IBM Extension**
integer-1

```cobol

```cobol

```cobol
     Sending field.

     Must be a positive integer.
```

```

```

Execution of the Format 1 SET statement depends upon the type of receiving field, as follows:

 Index-name receiving fields (index-name-1, and so on) are usually converted to a displacement value
  representing the occurrence number indicated by the sending field. To be valid, the resulting index-
  name value must correspond to an occurrence number in its associated table element. For the one
  exception, when the sending field is an index data item, the value in the index data item is placed in the
  index-name without change.

 Index data item receiving fields (identifier-1, and so on) are set equal to the contents of the sending
  field (which must be either an index-name or an index data item); no conversion takes place. A numeric
  integer or literal sending field must not be specified.

 Integer data item receiving fields (identifier-1, and so on) are set to the occurrence number associated
  with the sending field, which must be an index-name. An integer data item, an index data item, or a
  literal sending field must not be specified.

Table 34 on page 419 shows valid combinations of sending and receiving fields in a Format 1 SET
statement.

Table 34. Sending and Receiving Fields for Format 1 SET Statement

Sending Field      Index-name        Receiving Field               Integer Data Item

```cobol

```cobol

```cobol
                               Index Data Item                     Valid
                                                                   --
```

```

```

Index-name         Valid       Valid                               --

```cobol

```cobol

```cobol
                                                                   --
```

```

```

Index Data Item    Valid*      Valid*

Integer Data Item  Valid       --

Integer Literal    Valid       --

*No conversion takes place

Receiving fields are acted upon in the left-to-right order in which they are specified. Any subscripting or
indexing associated with an identifier's receiving field is evaluated immediately before the field is acted
upon.

The value used for the sending field is the value at the beginning of SET statement execution.

The value for an index-name after execution of a SEARCH or PERFORM statement may be undefined;
therefore, a Format 1 SET statement should reinitialize such index-names before other table-handling
operations are attempted.
> **IBM Extension**
If index-name-2 refers to a table that has a subordinate item that contains an OCCURS DEPENDING
ON clause, identifier-1 may receive undefined values. For more information, see "Appendix H. Complex
OCCURS DEPENDING ON" on page 629.
> **End of IBM Extension**
integer-2

```cobol

```cobol

```cobol
     This sending field must be an integer.
```

```

```

When Format 2 of the SET statement is executed, the contents of the receiving field are increased (UP BY)
or decreased (DOWN BY) by a value that corresponds to the number of occurrences represented by the
value of identifier-3 or integer-2.
> **IBM Extension**
If index-name-3 refers to a table that has a subordinate item that contains an OCCURS DEPENDING ON
clause, and if the ODO object is changed before executing a Format 2 SET Statement, index-name-3
cannot contain a value that corresponds to an occurrence number of its associated table. For more
information, see "Appendix H. Complex OCCURS DEPENDING ON" on page 629.
> **End of IBM Extension**
> **IBM Extension**
Format 6 - Procedure-Pointer Data Item

When Format 6 of the SET statement is executed, the current value of the receiving field is replaced by the
address value contained in the sending field.
SET Statement - Format 6

SET  procedure-pointer-data-item-1                TO


```cobol

```cobol

```cobol
                                  procedure-pointer-data-item-2

                     ENTRY        identifier-1                   Library Phrase
```

```

```

Linkage Phrase                                    literal-1


```cobol

```cobol

```cobol
                                  Linkage Phrase

                                         NULL
                                         NULLS

     LINKAGE                                      environment-name-1
                                                         PROGRAM
                            TYPE       IS
                                                       PROCEDURE
                                   PROGRAM
                                  PROCEDURE
```

```

```

Library Phrase


```cobol

```cobol

```cobol
                    LIBRARY       identifier-2
     IN                             literal-2
```

```

```

Procedure-pointer-data-item-1, procedure-pointer-data-item-2

```cobol

```cobol

```cobol
     Procedure-pointer-data-item-1 is the receiving field.

     They must be described as USAGE IS PROCEDURE-POINTER.
```

```

```

identifier-1

```cobol

```cobol

```cobol
     Must be defined as an alphanumeric item such that the value can be a program name. (For more
     information, see "PROGRAM-ID Paragraph" on page 74.) The procedure-pointer data item is set to the
     outermost COBOL program (an ILE procedure) of the same compilation unit, or to the program object
     (*PGM), named in identifier-1. The contents of the identifiers are affected by the *MONOPRC option of
     the CRTCBLMOD or CRTBNDCBL command.
```

```

```

literal-1

```cobol

```cobol

```cobol
     Must be nonnumeric and must conform to the rules for formation of program-names. The literals
     are affected by the *MONOPRC option of the CRTCBLMOD or CRTBNDCBL command. The procedure-
     pointer data item can be set to the outermost COBOL program (an ILE procedure) of the same
     compilation unit, the outermost COBOL program (an ILE procedure) in another compilation unit, an
     ILE procedure (written in another ILE language), or a program object (*PGM). The procedure-pointer

     data item cannot be set to a nested COBOL program even if the nested COBOL program of the
     specified name is visible from the point of SET. The LINKAGE TYPE phrase of the ENTRY clause, along
     with the LINKAGE TYPE clause of the SPECIAL-NAMES paragraph and the LINKLIT parameter of the
     CRTCBLMOD or CRTBNDCBL command determine the type of object that the procedure-pointer data
     item is set to.
```

```

```

LINKAGE TYPE Phrase

The LINKAGE TYPE phrase is used to specify the type of program that the procedure-pointer data item
is set to. It could be set to the address of a separately compiled program object (*PGM) or a procedure
within a program.

environment-name-1

```cobol

```cobol

```cobol
     The type of program that procedure-pointer-data-item-1 will be set to. Environment-name-1 can be
     defined as:

      PGM (a program object, or *PGM)
      PRC (a procedure)
```

```

```

PROGRAM

```cobol

```cobol

```cobol
     Procedure-pointer-data-item-1 is set to a program object (*PGM).
```

```

```

PROCEDURE

```cobol

```cobol

```cobol
     Procedure-pointer-data-item-1 is set to a procedure.
```

```

```

NULL(S)

```cobol

```cobol

```cobol
     Sets the receiving field to contain the value of an invalid address.
```

```

```

IN LIBRARY Phrase

The IN LIBRARY phrase is valid only for setting a procedure pointer data item to an IBM i program object.
That is, a linkage of program must be specified, whether implicitly or explicitly, on the SET statement.

identifier-2

```cobol

```cobol

```cobol
     Must be an alphanumeric data item. The contents of identifier-2 must represent a valid IBM i library
     name. IBM i library names are at most 10 characters long; the first 10 characters of identifier-2 are
     used to form the library name.
```

```

```

literal-2

```cobol

```cobol

```cobol
     Must be nonnumeric and can be a maximum of 10 characters.
```

```

```

Identifier-2 and literal-2 are not affected by the *MONOPRC compiler option, and can contain an IBM i
extended name.
> **End of IBM Extension**
> **IBM Extension**

```cobol

```cobol

```cobol
      Format 8 - Locale

         Format 8 of the SET statement allows you to set and query the locale categories of the current locale.
         A locale is a system object containing language and cultural information. For example, a locale contains
         the appropriate format for a date or time in a particular region of the world. The information in a locale
         is divided into locale categories. For example, locale category LC_TIME contains information about date
         and time formats. For each run unit there is a DEFAULT locale, a current locale, and from zero to many
         specific locales. The current locale is altered by setting some or all of its locale categories to the DEFAULT
         or a specific locale. The name of the specific locale to which a locale category (of the current locale) was
         set can be placed into an identifier. The contents of a locale category can be changed by setting the locale
         category from:
          The system default
          A locale defined in an alphanumeric elementary data item
          The mnemonic-name specified in the SPECIAL-NAMES paragraph.
         Each locale category specified remains in effect for the duration of the run unit or until another SET
         statement specifying the category is processed.
```

```

```

Set Statement - Format 8

SET LOCALE                     LC_ALL

```cobol

```cobol

```cobol
                           LC_COLLATE

                             LC_CTYPE
                          LC_MESSAGES
                          LC_MONETARY
                           LC_NUMERIC

                              LC_TIME
                               LC_TOD
```

```

```

INTO identifier-10


```cobol

```cobol

```cobol
                                                      LIBRARY identifier-11
                                       IN
```

```

```

FROM                                   DEFAULT


```cobol

```cobol

```cobol
            identifier-12

                                                        LIBRARY  identifier-13
                                         IN
                                       mnemonic-name-2
```

```

```

LC_ALL

```cobol

```cobol

```cobol
     Locale categories LC_COLLATE, LC_CTYPE, LC_MESSAGES, LC_MONETARY, LC_NUMERIC, LC_TIME,
     and LC_TOD, as well as any other categories included in the locale.
```

```

```

LC_COLLATE

```cobol

```cobol

```cobol
     The locale category that defines collation sequence.
```

```

```

LC_CTYPE

```cobol

```cobol

```cobol
     The locale category that defines character classification and character type.
```

```

```

LC_MESSAGES

```cobol

```cobol

```cobol
     The locale category that defines formatting of informative and diagnostic messages, and interactive
     responses.
```

```

```

LC_MONETARY

```cobol

```cobol

```cobol
     The locale category that defines monetary formatting.
```

```

```

LC_NUMERIC

```cobol

```cobol

```cobol
     The locale category that defines numeric formatting.
```

```

```

LC_TIME

```cobol

```cobol

```cobol
     Thelocale category that defines date and time formatting.
```

```

```

LC_TOD

```cobol

```cobol

```cobol
     The locale category that defines definitions of time zone differences, time zone names, and Daylight
     Saving Time start and end points.
```

```

```

identifier-10

```cobol

```cobol

```cobol
     The value of identifier-10 references a locale-category. Identifier-10 must be an elementary
     alphanumeric data item. If the INTO phrase is specified, the identification of the current locale for
     the specified category is stored in the data item referenced by identifier-10. The INTO phrase is
     processed before the FROM phrase, using the rules of the MOVE statement for an alphanumeric-to-
     alphanumeric move.

                                                                                Procedure Division 425
         DEFAULT
              Sets the locale category to the current default. The default locale exists at the time a run unit is
              activated, and remains the default for the duration of the run unit. The default locale also becomes
              the current locale at the time a run unit is activated, and remains the current locale until it is switched
              using Format 8 of the SET statement.

         identifier-12
              The value of identifier-10 references a locale-category. Identifier-12 must reference an elementary
              alphanumeric data item. If the locale specified in identifier-12 is not available, an operating system
              escape message is issued. If the FROM phrase is specified, the current locale for the specified
              category is set to the content of the data item referenced by identifier-12. The identification of the
              current locale is stored using the rules of the MOVE statement for an alphanumeric-to-alphanumeric
              move.

         mnemonic-name-2
              If the locale specified in mnemonic-name-2 is not available, an operating system escape message
              is issued. If the FROM phrase is specified, the current locale for the specified category is set to the
              locale category identified by mnemonic-name-2.

       IN LIBRARY Phrase

         The IN LIBRARY phrase is used to specify the IBM i library where the locale object exists. For the INTO
         clause, identifier-11 is updated with the library name for the specified locale category. For the FROM
         clause, identifier-12 is used to locate the locale object that the locale category will be set to.
         identifier-11, identifier-13

              Must be an elementary alphanumeric data item. The contents of identifier-11 or identifier-13 must
              represent a valid IBM i library name. IBM i library names are at most 10 characters long; the first 10
              characters of identifier-2 are used to form the library name.
              If identifier-13 is not specified, a library of *LIBL is assumed. Otherwise, identifier-13 must contain
              the library where the locale object name, specified in identifier-12, exists. If identifier-11 is specified,
              it will contain the library name of the locale object to which the current locale category was last set. If
              the locale name in identifier-10 is DEFAULT, identifier-11 will be set to spaces.
         Identifier-11 and identifier-13 are not affected by the *MONOPRC compiler option, and can contain an
         IBM i extended name.
```

```

```

> **End of IBM Extension**
```cobol

```cobol

```cobol
          The key comparisons are performed according to the rules for comparison of operands in a relation
           condition (see "Relation Condition" under "Conditional Expressions" on page 233).

      ASCENDING/DESCENDING KEY Phrase (format 2)

         This phrase specifies that table elements are to be processed in ascending or descending sequence,
         based on the specified phrase and sort keys.

         data-name-1
              Specifies a KEY data name that is subject to the following rules:

               The data item that is identified by a key data-name must be the same as, or subordinate to, the data
                item that is referenced by data-name-2.

               KEY data items can be qualified.
               KEY data items can belong to any of the following data categories:

                - Alphabetic, alphanumeric, alphanumeric-edited
                - Numeric (except numeric with usage NATIONAL)
                - Numeric-edited (with usage DISPLAY or NATIONAL)
                - Internal floating-point or display floating-point
                - National or national-edited
               KEY data items cannot be:

                - Variably located
                - Group items that contain variable-occurrence data items
                - Category numeric that is described with usage NATIONAL (national decimal item)
                - Category external floating-point that is described with usage NATIONAL (national floating-point

                    item)
                - Category DBCS
                - USAGE OBJECT, USAGE POINTER, USAGE PROCEDURE-POINTER, or USAGE FUNCTION-

                    POINTER
                - Subscripted
               If the data item that is identified by a KEY data-name is subordinate to data-name-2, the following
                rules apply:

                - The data item cannot be described with an OCCURS clause.
                - The data item cannot be subordinate to an entry that is also subordinate to data-name-2 and that

                    contains an OCCURS clause.

         The KEY phrase can be omitted only if the description of the table that is referenced by data-name-2
         contains a KEY phrase.

         The words ASCENDING and DESCENDING are transitive across all occurrences of data-name-1 until
         another word ASCENDING or DESCENDING is encountered.
```

```

```

The data items that are referenced by data-name-1 are key data items, and these data items determine
the order in which the sorted table elements are stored. The order of significance of the keys is the
order in which data items are specified in the SORT statement, without regard to the association with
ASCENDING or DESCENDING phrases.

The SORT statement sorts the table that is referenced by data-name-2 and presents the sorted table in
data-name-2. The sorting order is determined by either the ASCENDING and DESCENDING phrases (if
specified), or by the KEY phrase that is associated with data-name-2.

The direction of the sorting operation depends on the specification of the ASCENDING or DESCENDING
keywords:

 When ASCENDING is specified, the sequence is from the lowest key value to the highest one.
 When DESCENDING is specified, the sequence is from the highest key value to the lowest one.
 If the KEY data item is described with usage NATIONAL, the sequence of the KEY values is based on the

  binary values of the national characters.
 If the KEY data item is internal floating-point, the sequence of key values is in the numeric order.
 When the COLLATING SEQUENCE phrase is not specified, the EBCDIC sequence is used for key data

  items of alphabetic, alphanumeric, alphanumeric-edited, external floating-point, and numeric-edited
  categories. For all the other key data items, the comparisons are performed according to the rules for
  comparison of operands in a relation condition.
 When the COLLATING SEQUENCE phrase is specified, the indicated collating sequence is used for
  key data items of alphabetic, alphanumeric, alphanumeric-edited, external floating-point, and numeric-
  edited categories. For all the other key data items, the comparisons are performed according to the
  rules for comparison of operands in a relation condition.

To determine the relative order in which table elements are stored, the contents of corresponding key
data items are compared according to the rules for comparison of operands in a relation condition. The
sorting starts with the most significant key data item with the following rules:

 If the contents of the corresponding key data items are not equal and the key is associated with the
  ASCENDING phrase, the table element that contains the key data item with the lower value has the
  lower occurrence number.

 If the contents of the corresponding key data items are not equal and the key is associated with the
  DESCENDING phrase, the table element that contains the key data item with the higher value has the
  lower occurrence number.

 If the contents of the corresponding key data items are equal, the determination is based on the
  contents of the next most significant key data item.

If the KEY phrase is not specified, the sequence is determined by the KEY phrase in the data description
entry of the table that is referenced by data-name-2.

If the KEY phrase is specified, it overrides any KEY phrase specified in the data description entry of the
table that is referenced by data-name-2.

If data-name-1 is omitted, the data item that is referenced by data-name-2 is the key data item.

DUPLICATES Phrase (format 1)

If the DUPLICATES phrase is specified, and the contents of all the key elements associated with one
record are equal to the corresponding key elements in one or more other records, the order of these
records is as follows:

 The order of the associated input files as specified in the SORT statement. Within a given file the order is
  that in which the records are accessed from that file.

 The order in which these records are released by an input procedure, when an input procedure is
  specified.

If the DUPLICATES phrase is not specified, the order of these records is undefined.


```cobol

```cobol

```cobol
                                                                                                               Procedure Division 431
      DUPLICATES Phrase (format 2)

         When both of the following conditions are met, the contents of table elements are in the relative order
         that is the same as the order before sorting operation:

          The DUPLICATES phrase is specified.
          The contents of all the key data items that are associated with one table element are equal to the

           contents of corresponding key data items that are associated with one or more other table elements.

         If the DUPLICATES phrase is not specified and the second condition exists, the relative order of the
         contents of these table elements is undefined.

      COLLATING SEQUENCE Phrase (both formats)

         This phrase specifies the collating sequence to be used in nonnumeric comparisons for the KEY data
         items in this sorting operation.

         The COLLATING SEQUENCE phrase has no effect for keys that are not alphabetic or alphanumeric.

         alphabet-name-1
              Must be specified in the alphabet-name-1 clause of the SPECIAL-NAMES paragraph. Any one of the
              alphabet-name-1 clause options may be specified. See "SPECIAL-NAMES Paragraph" on page 82 for
              a list of alphabet-name-1 clause options and their meanings.

         When the COLLATING SEQUENCE phrase is omitted, the PROGRAM COLLATING SEQUENCE clause (if
         specified) in the OBJECT-COMPUTER paragraph specifies the collating sequence to be used.

         When both the COLLATING SEQUENCE phrase and the PROGRAM COLLATING SEQUENCE clause are
         omitted, the EBCDIC collating sequence is used.

      USING Phrase

         file-name-2, ...
              The input files.

         When the USING phrase is specified, all the records in file-name-2, ... (that is, the input files) are
         transferred automatically to file-name-1. At the time the SORT statement is executed, these files must
         not be open; the compiler opens, reads, makes records available, and closes these files automatically. If
         EXCEPTION/ERROR procedures are specified for these files, the compiler makes the necessary linkage to
         these procedures. The input files must be sequential, relative or indexed files.

         All input files must specify sequential or dynamic access mode, and must be described in FD entries in the
         Data Division.

      INPUT PROCEDURE Phrase

         This phrase specifies the name of a procedure that is to select or modify input records before the sorting
         operation begins.
         procedure-name-1

              Specifies the first (or only) section or paragraph in the input procedure.
         procedure-name-2

              Specifies the last section or paragraph in the input procedure.

         The input procedure may consist of any procedure needed to select, modify, or copy the records that
         are made available one at a time by the RELEASE statement to the file referenced by file-name-1. The
         range includes all statements that are executed as the result of a transfer of control by CALL, EXIT,
         GO TO, and PERFORM statements in the range of the input procedure, as well as all statements in
         declarative procedures that are executed as a result of the execution of statements in the range of the
         input procedure. The range of the input procedure must not cause the execution of any MERGE, RETURN,
         or SORT statement.
```

```

```

If an input procedure is specified, control is passed to the input procedure before file-name-1 is
sequenced by the SORT statement. The compiler inserts a return mechanism at the end of the last
statement in the input procedure. When control passes the last statement in the input procedure, the
records that have been released to file-name-1 are sorted.

GIVING Phrase

file-name-3, ...

```cobol

```cobol

```cobol
     The output files.
```

```

```

When the GIVING phrase is specified, all the sorted records in file-name-1 are automatically transferred
to the output files (file-name-3, ... ). At the time the SORT statement is executed, this file must not be
open.

If the output files contain variable length records, the size of the records contained in file-name-1 must
not be less than the smallest record nor greater than the largest described for the output files. If the
output files contain fixed length records, the size of the records contained in file-name-1 must not be
greater than the largest record described for the output files.

For each of the files referenced by file-name-3, the execution of the SORT statement causes the following
actions to be taken:

 The processing of the file is initiated. The initiation is performed as if an OPEN statement with the
  OUTPUT phrase has been executed.

 The sorted logical records are returned and written onto the file. Each record is written as if a
  WRITE statement without any optional phrases had been executed. The records overwrite the previous
  contents, if any, of the file.
> **IBM Extension**
  If file-name-3 is a logical database file, the records are added to the end of the file.
> **End of IBM Extension**
START Statement


```cobol

```cobol

```cobol
         The START statement provides a means of positioning within an indexed or relative file for subsequent
         sequential record retrieval. This positioning is achieved by comparing the key values of records in the file
         with the value you place in the RECORD KEY portion of a file's record area (for an indexed file), or in the
         RELATIVE KEY data item (for a relative file) prior to execution of the START statement.
         Note: When the START statement is executed, the associated indexed or relative file must be open in
         INPUT or I-O mode.
```

```

```

START Statement - Format                                          NO LOCK 1


```cobol

```cobol

```cobol
     START file-name-1

                                                       WITH
```

```

```

KEY                                                               EQUAL                                      data


```cobol

```cobol

```cobol
         IS                                                                             TO

                                                                                 =

                                                                  GREATER

                                                                                        THAN

                                                                                 >

                                                                  NOT LESS

                                                                                        THAN

                                                                                 NOT <

                                                         GREATER                        OR EQUAL

                                                                  THAN                            TO

                                                                                 >=
```

```

```

FORMAT 1 2                                                   identifier-1

```cobol

```cobol

```cobol
                             IS                                literal-1
```

```

```

NULL-KEY-MAP 1                                                    identifier-2

```cobol

```cobol

```cobol
                                    IS
```

```

```

INVALID                                                  imperative-statement-1


```cobol

```cobol

```cobol
             KEY

                     NOT INVALID                             imperative-statement-2               END-START
                                                    KEY
```

```

```

data


```cobol

```cobol

```cobol
           EXTERNALLY-DESCRIBED-KEY 1

                         data-name-1
```

```

```

Notes:

```cobol

```cobol

```cobol
    1 IBM Extension
    2 Applies only to indexed files on DATABASE devices
```

```

```

NO LOCK Phrase
> **IBM Extension**
The NO LOCK phrase prevents the START operation from obtaining record locks on files that are opened
in I-O (update) mode. In addition, a START statement bearing the NO LOCK phrase will be successful even


```cobol

```cobol

```cobol
                                                                                                             Procedure Division 435
         if the record that satisfies the key value comparison has been locked by another job. A START statement
         bearing this phrase releases records that have been locked by a previous START operation.
         If this phrase is used for a file that is not open in I-O mode, an error message is issued.
         For information about file and record locking, see the IBM Rational Development Studio for i: ILE COBOL
         Programmer's Guide.
```

```

```

> **End of IBM Extension**
> **IBM Extension**

```cobol

```cobol

```cobol
              Multiple data-names can be specified. All data-names, following the initial data-name, are syntax
              checked only.
```

```

```

> **End of IBM Extension**
> **IBM Extension**
NULL-KEY-MAP IS Phrase

Specifies the null key map of the record for the START operation according to the value specified for
identifier-2. Identifier-2 must be a boolean or alphanumeric item.

Identifier-2 can be subscripted or reference modified.

If the file has alternate keys, identifier-2 is associated with the null key map of the current key of
reference.

This phrase can only be specified for a file with the ALWNULL attribute and a device type of DATABASE
specified in the ASSIGN clause. If one of the key fields is null-capable and the NULL-KEY-MAP phrase is
not used, a null-key-map with all boolean zeroes is used.

Example of NULL-KEY-MAP IS Phrase

In this example, the following values represent the key in a file, which contains 3 fields of 2 bytes each.
The key is defined by the following code in the File Section:

INPUT-OUTPUT SECTION.

FILE-CONTROL.

SELECT FILE-1 ASSIGN to DATABASE-FILE1-ALWNULL

ACCESS is DYNAMIC RECORD KEY IS FULL-PRODUCT-CODE IN FILE-1

ORGANIZATION IS INDEXED.

FD FILE-1.

01 FULL-PRODUCT-CODE.

05 TYPE-CODE       PIC X(2).

05 COLOR-CODE      PIC X(2).

05 LOCATION-CODE PIC X(2).

WORKING-STORAGE SECTION.

01 FILE1-N.

05 FULL-PRODUCT-CODE-NKM.


```cobol

```cobol

```cobol
        06 FILLER         PIC X VALUE ZERO.

        06 COLOR-CODE-NF  PIC 1 VALUE B"0".

        06 LOCATION-CODE-NF PIC 1 VALUE B"0".
```

```

```

Fields 2 and 3 are null-capable, where '-' indicates null, and xx indicates any value. The following are
representations of the records in the file:

NN----
NN--xx
NNxx--

Consider the following START statement:

START FILE-1

```cobol

```cobol

```cobol
       NULL-KEY-MAP IS FULL-PRODUCT-CODE-NKM
       INVALID KEY DISPLAY "No data in system for product code " TYPE-CODE
       GO TO ERROR-ROUTINE
       END-START.
```

```

```

If the null-key-map in the START statement has a value of 010, the pointer is set to point to the record
with the key NN--xx. If the null-key-map in the START statement has a value of 011, the pointer is set to
point to the record with the key NN----.

For more information about using null-capable fields, refer to the IBM Rational Development Studio for i:
ILE COBOL Programmer's Guide.
> **End of IBM Extension**
When the KEY phrase is not specified, the key data item used for the EQUAL TO comparison is the prime
RECORD KEY.

data-name-1

```cobol

```cobol

```cobol
     Can be any of the following:

      The prime RECORD KEY.

      An alphanumeric data item within a record description for a file whose leftmost character position
       corresponds to the leftmost character position of that record key; it may be qualified. The data item
       must be less than or equal to the length of the record key for the file.

                                                                Procedure Division 439
```

```

```

The file position indicator points to the first record in the file whose key field satisfies the comparison.
If the operands in the comparison are of unequal lengths, the comparison proceeds as if the longer
field were truncated on the right to the length of the shorter field. All other numeric and nonnumeric
comparison rules apply, except that the PROGRAM COLLATING SEQUENCE clause, if specified, has no
effect.

When START statement execution is successful, the RECORD KEY with which data-name-1 is associated
becomes the key of reference for subsequent READ statements.

When START statement execution is unsuccessful, the key of reference is undefined.
> **IBM Extension**
For indexed files of device type DATABASE, the meaning of the comparison can be affected by the type of
key fields in the record area defined for the file. Key fields on this system can be defined as multiple fields,
each of which can be in ascending or descending sequence. The system establishes a sequence (keyed
sequence access path) for the records based on the values contained in the record key for the format
and the sequencing specified in DDS. When a START statement is processed, the request is interpreted as
follows:

COBOL Comparison                         System Result
GREATER THAN                             AFTER
NOT LESS THAN                            EQUAL TO or AFTER

For example, when a statement is processed using the comparison of GREATER THAN, a search is
made of these sequenced records for the first record after the search argument specified by the START
statement. If the file was sequenced using descending keys, the file position indicator would point to a
record with a key less than the one specified and not greater than that specified in the START statement.
> **End of IBM Extension**
When STOP literal is specified, the literal is communicated to the system operator for batch jobs and to
the work station for interactive jobs. Program execution is suspended. Execution is resumed only after
operator intervention.

The operator response determines the action to be taken.

  Operator

```cobol

```cobol

```cobol
     Response Action
```

```

```

  G (default)

```cobol

```cobol

```cobol
     Continue at next instruction.
```

```

```

  C

```cobol

```cobol

```cobol
     Terminate the execution of all programs up to and including the program at the nearest control
     boundary. If the nearest control boundary is a hard control boundary then escape message CEE9901
     is issued to the caller of the COBOL run unit. For batch jobs, the job is canceled if the ENDSEV
     parameter (see CRTJOBD CL command) for the job contains a value that is less than or equal to the
     severity of the message.
```

```

```

  D

```cobol

```cobol

```cobol
     Dump COBOL identifiers and then perform the same action as C.
```

```

```

  F

```cobol

```cobol

```cobol
     Dump COBOL identifiers and file information and then perform the same action as C.
```

```

```

The output of the STOP literal contains the program-name. The literal is contained in the second level
text, and is displayed when the Help key is used.

The STOP literal statement is useful for special situations (a special tape or disk must be mounted, a
specific daily code must be entered, and so forth) when operator intervention is needed during program
execution. However, the ACCEPT and DISPLAY statements are preferred when operator intervention is
needed.

When STOP RUN is specified, execution of all programs up to and including the program at the nearest
control boundary is ended, and control is returned to the program prior to the control boundary. If the
nearest control boundary is a hard control boundary, then STOP RUN causes the activation group (run
unit) to end, which in turn causes all files scoped to the activation group to be closed. If a STOP RUN
statement appears in a sequence of imperative statements, it must be the last or only statement in the
sequence.

In each case above, the calling program could be the system. If it is, execution of the run unit ceases, and
control transfers to the operating system.

Also, if the main program is called by a program written in a language that does not follow COBOL linkage
conventions, return will be to this calling program.

For details on the behavior of the STOP RUN statement under various conditions, see "Returning from an
ILE COBOL Program" in IBM Rational Development Studio for i: ILE COBOL Programmer's Guide.


```cobol

```cobol

```cobol
                         Procedure Division 441
```

```

```

> **IBM Extension**

```cobol

```cobol

```cobol
      RETURN-CODE Special Register

         The RETURN-CODE special register can be used to pass return code information (that is, a numeric value)
         from a program to its caller (either a calling program or the system).
         You can set the RETURN-CODE special register before executing an EXIT PROGRAM, GOBACK, or STOP
         RUN statement.
         RETURN-CODE has the implicit definition:

                 01 RETURN-CODE GLOBAL PICTURE S9999 USAGE BINARY VALUE 0

         This special register may be used anywhere in a program where a data-item with a data definition
         of PICTURE S9999 USAGE BINARY is allowed. When used in nested programs, the RETURN-CODE
         special register is implicitly defined as GLOBAL in the outermost program. When a COBOL subprogram
         terminates, the contents of the RETURN-CODE special register of the subprogram are transferred into the
         RETURN-CODE special register of the calling program. When the main COBOL program terminates, and
         control returns to the operating system, the special register content is returned to the operating system as
         a user return code.
         Note that the main COBOL program must be the first program in an activation group, so normally this
         COBOL program should not be compiled with option ACTGRP(*CALLER), if you want the contents of the
         RETURN-CODE special register to be returned as a user return code for the job. The user return code can
         be retrieved by the calling program by calling API QUSRJOBI with format JOBI0600.
         For the first call to a program, the RETURN-CODE special register is initialized to zero, which is the normal
         return code for successful completion. The field will be re-set to zero on subsequent calls to a program
         that has been cancelled or which possesses the INITIAL attribute. Otherwise, the RETURN-CODE special
         register will not be re-set, it will be unchanged from the value it contained after the previous call.
         You can specify the RETURN-CODE special register in a function wherever an integer argument is allowed.
         For more information on passing return code information, see the IBM Rational Development Studio for i:
         ILE COBOL Programmer's Guide.
```

```

```

> **End of IBM Extension**
> **IBM Extension**
If one of identifier-1, identifier-2, or identifier-3 is a DBCS data item, then all of them must be DBCS
data items and all literals must be DBCS literals.

If one of identifier-1, identifier-2, or identifier-3 is a national data item, then all of them must be
national data items.

If one of literal-1 or literal-2 is a DBCS literal, then they must both be DBCS literals and identifier-1
through identifier-3 must be DBCS data items.

SPACE is the only figurative constant allowed for DBCS items.
> **End of IBM Extension**
```cobol

```cobol

```cobol
      POINTER Phrase

         identifier-4
              Represents the pointer field, which points to a character position in the receiving field.

              It must be an elementary integer data item large enough to contain a value equal to the length of the
              receiving area plus 1. The pointer field must not contain the symbol P in its PICTURE character-string.
```

```

```

> **IBM Extension**

```cobol

```cobol

```cobol
              When identifier-3 is a DBCS data item, identifier-4 indicates the relative DBCS character position in
              the receiving field.
```

```

```

> **End of IBM Extension**
ROUNDED Phrase

For information on the ROUNDED phrase, and for operand considerations, see "ROUNDED Phrase" on
page 255.

SIZE ERROR Phrases

For information on the SIZE ERROR phrases, and for operand considerations, see "SIZE ERROR Phrases"
on page 256.

CORRESPONDING Phrase (Format 3)

The CORRESPONDING phrase (CORR) allows operations to be performed on elementary numeric data-
items of the same name if the group items to which they belong are specified.

END-SUBTRACT Phrase

This explicit scope terminator delimits the scope of the SUBTRACT statement. END-SUBTRACT converts
a conditional SUBTRACT statement into an imperative statement so that it can be nested in another
conditional statement.


```cobol

```cobol

```cobol
                                                                                                               Procedure Division 449
         For more information, see "Delimited Scope Statements" on page 252.
```

```

```

UNSTRING Statement


```cobol

```cobol

```cobol
         The UNSTRING statement causes contiguous data in a sending field to be separated and placed into
         multiple receiving fields.
         One UNSTRING statement can be written instead of a series of MOVE statements.
         UNSTRING Statement - Format

                UNSTRING identifier-1

       DELIMITED                                                        identifier-2  OR Phrase

                                           BY                     ALL   literal-1
```

```

```

INTO                identifier-4 DELIMITER Phrase COUNT Phrase


```cobol

```cobol

```cobol
                                           POINTER identifier-7

              WITH

       TALLYING                                           identifier-8
                                           IN

                              OVERFLOW imperative-statement-1
              ON

                     NOT                       OVERFLOW imperative-statement-2
                                       ON

                     END-UNSTRING
```

```

```

OR Phrase


```cobol

```cobol

```cobol
                OR                             identifier-3
                                ALL              literal-2
```

```

```

DELIMITER Phrase

DELIMITER                                           identifier-5

```cobol

```cobol

```cobol
                                     IN
```

```

```

COUNT Phrase

COUNT                                      identifier-6


```cobol

```cobol

```cobol
              IN
```

```

```

identifier-1

```cobol

```cobol

```cobol
     Represents the sending field.

     It must be an alphanumeric data item; it cannot be reference modified. Data is transferred from this
     field to the receiving fields.
```

```

```

> **IBM Extension**

```cobol

```cobol

```cobol
     Identifier-1 can be a DBCS or national data-item.
```

```

```

> **End of IBM Extension**
literal-1, literal-2


```cobol

```cobol

```cobol
     Each must be a nonnumeric literal; each may be any figurative constant except the ALL literal. When a
     figurative constant is specified, it is considered to be a 1-character nonnumeric literal.
```

```

```

> **IBM Extension**

```cobol

```cobol

```cobol
     If either literal is a DBCS literal, then both must be DBCS literals. If either literal is a national literal,
     then both must be national literals. The figurative constant SPACE can be used as a DBCS or national
     literal.
```

```

```

> **End of IBM Extension**
```cobol

```cobol

```cobol
     When DELIMITED BY ALL is not specified, and two or more contiguous occurrences of any delimiter
     are encountered, the current data receiving field is filled with spaces or zeros, according to the
     description of the data receiving field.
```

```

```

> **IBM Extension**

```cobol

```cobol

```cobol
     If the current receiving field is a national item, it is padded or filled as needed with the 'national to
     national' padding character specified in the NTLPADCHAR compiler or PROCESS statement option.
```

```

```

> **End of IBM Extension**
> **IBM Extension**

```cobol

```cobol

```cobol
              Identifier-4 can be a DBCS or national data-item.
```

```

```

> **End of IBM Extension**
```cobol

```cobol

```cobol
              The DELIMITER IN phrase can be specified only if the DELIMITED BY phrase is specified. The
              identifiers must not be defined as alphanumeric-edited or numeric-edited items. If no delimiter is
              found in identifier-1, then identifier-5 is space filled.
```

```

```

> **IBM Extension**

```cobol

```cobol

```cobol
              If identifier-5 is a national item, it is padded or filled as needed with the 'national to national' padding
              character specified in the NTLPADCHAR compiler or PROCESS statement option.
```

```

```

> **End of IBM Extension**
```cobol

```cobol

```cobol
              The COUNT IN phrase must not be specified unless the DELIMITED BY phrase is specified.
```

```

```

POINTER Phrase

identifier-7

```cobol

```cobol

```cobol
     Identifier-7, an integer data-item defined without the symbol P in the PICTURE string, contains a
     value that indicates a relative position in the sending field. When this phrase is specified, the user
     must initialize this field before execution of the UNSTRING statement is begun.
```

```

```

TALLYING IN Phrase

identifier-8

```cobol

```cobol

```cobol
     Identifier-8 is the field-count field, initialized by the user through an integer data-item defined
     without the symbol P in the PICTURE string, and increased by the number of data receiving fields
     acted upon in this execution of the UNSTRING statement.
```

```

```

ON OVERFLOW Phrases

Imperative-statement-1 is executed when:

 The pointer value (explicit or implicit) is less than 1
 The pointer value (explicit or implicit) exceeds a value equal to the length of the sending field
 All data receiving fields have been acted upon, and the sending field still contains unexamined

  characters.

When any of the above conditions occurs:

1. An overflow condition exists, and no more data is transferred
2. The UNSTRING operation is terminated
3. The NOT ON OVERFLOW phrase, if specified, is ignored
4. Control is transferred to the end of the UNSTRING statement or, if the ON OVERFLOW phrase is


```cobol

```cobol

```cobol
    specified, to imperative-statement-1.
```

```

```

If control is transferred to imperative-statement-1, execution continues according to the rules for each
statement specified in imperative-statement-1. If a procedure branching or conditional statement that
causes explicit transfer of control is executed, control is transferred according to the rules for that
statement; otherwise, upon completion of the execution of imperative-statement-1, control is transferred
to the end of the UNSTRING statement.

If conditions that would cause an overflow condition are not encountered, the ON OVERFLOW phrase,
if specified, is ignored. If the NOT ON OVERFLOW phrase is specified, control is transferred to imperative-
statement-2; otherwise, control is transferred to the end of the UNSTRING statement.

If control is transferred to imperative-statement-2, execution continues according to the rules for each
statement specified in imperative-statement-2. If a procedure branching or conditional statement that
causes explicit transfer of control is executed, control is transferred according to the rules for that
statement. Otherwise, upon completion of the execution of imperative-statement-2, control is transferred
to the end of the UNSTRING statement.

END-UNSTRING Phrase

This explicit scope terminator serves to delimit the scope of the UNSTRING statement. END-UNSTRING
permits a conditional UNSTRING statement to be nested in another conditional statement. END-
UNSTRING may also be used with an imperative UNSTRING statement.

For more information, see "Delimited Scope Statements" on page 252.

Data Flow

When the UNSTRING statement is initiated, data is transferred from the sending field to the current data
receiving field, according to the following rules (the current data receiving field is identifier-4):


```cobol

```cobol

```cobol
                                                                                                               Procedure Division 453
           1. If the POINTER phrase is not specified, the sending field character-string is examined, beginning with
               the leftmost character. If the POINTER phrase is specified, the field is examined, beginning at the
               relative character position specified by the value in the pointer field.

           2. If the DELIMITED BY phrase is specified, the examination proceeds from left to right, character-by-
               character, until a delimiter is encountered. If the end of the sending field is reached before a delimiter
               is found, the examination ends with the last character in the sending field. If there are more receiving
               fields, the next one is selected, otherwise, an overflow condition occurs.

           3. If the DELIMITED BY phrase is not specified, the number of characters examined is equal to the size
               of the current data receiving field, which depends on its data category:

                a. If the receiving field is alphanumeric or alphabetic, the number of characters examined is equal to
                   the number of characters in the current receiving field.

                b. If the receiving field is numeric, the number of characters examined is equal to the number of
                   characters in the integer portion of the current receiving field.

                c. If the receiving field is described with the SIGN IS SEPARATE clause, the number of characters
                   examined is one less than the size of the current receiving field.

               d. If the receiving field is described as a variable-length data item, the number of characters
                   examined is determined by the size of the current receiving field at the beginning of the
                   UNSTRING operation.

           4. The examined characters (excluding any delimiter characters) are treated as an alphanumeric
               elementary item, and are moved into the current data receiving field, according to the rules for the
               MOVE statement (see "MOVE Statement" on page 356).

           5. If the DELIMITER IN phrase is specified, the delimiting characters in the sending field are treated as
               an elementary alphanumeric item and are moved to the current delimiter receiving field, according
               to the rules for the MOVE statement. If the delimiting condition is the end of the sending field, the
               current delimiter receiving field is filled with spaces.

           6. If the COUNT IN phrase is specified, a value equal to the number of examined characters (excluding
               any delimiters) is moved into the data count field, according to the rules for an elementary move.

           7. If the DELIMITED BY phrase is specified, the sending field is further examined, beginning with the
               first character to the right of the delimiter.

           8. If the DELIMITED BY phrase is not specified, the sending field is further examined, beginning with the
               first character to the right of the last character examined.

           9. For each succeeding data receiving field, the preceding procedure is repeated either until all the
               characters in the sending field have been transferred, or until there are no more unfilled data
               receiving fields.

         10. When the POINTER phrase is specified, the value of the pointer field behaves as if it were increased
               by 1 for each examined character in the sending field. When this execution of the UNSTRING
               statement is completed, the pointer field contains a value equal to its initial value, plus the number of
               characters examined in the sending field.

         11. When the TALLYING phrase is specified, then, when this execution of the UNSTRING statement is
               completed, the field-count field contains a value equal to the initial value, plus the number of data
               receiving areas acted upon.

         Note: All subscripting, reference modification, variable-length calculations, or function evaluations are
         performed only once, at the beginning of the execution of the UNSTRING statement.

         If any of the UNSTRING statement identifiers are subscripted or indexed, the subscripts and indexes are
         evaluated as follows:

          Any subscripting or indexing associated with the sending field, the pointer field, or the field-count field
           is evaluated only once, immediately before any data is transferred to any of the receivers.

          Any subscripting or indexing associated with the delimiters, the data and delimiter receiving fields, or
           the data-count fields, is evaluated immediately before the transfer of data into the affected data item.

         Figure 26 on page 455 illustrates the rules of execution for the UNSTRING statement.
```

```

```

Figure 26. Results of UNSTRING Statement Execution

1

```cobol

```cobol

```cobol
     3 characters are placed in ID-R1.
```

```

```

2

```cobol

```cobol

```cobol
     Because ALL * is specified, all consecutive asterisks are processed, but only one asterisk is placed in
     ID-D1.
```

```

```

3

```cobol

```cobol

```cobol
     5 characters are placed in ID-R2.
```

```

```

4

```cobol

```cobol

```cobol
     A ? is placed in ID-D2. The current receiving field is now ID-R3.
```

```

```

5

```cobol

```cobol

```cobol
     A ? is placed in ID-D3; ID-R3 is filled with spaces; no characters are transferred, so 0 is placed in
     ID-C3.
```

```

```

6

```cobol

```cobol

```cobol
     No delimiter is encountered before 5 characters fill ID-R4; 8 is placed in ID-C4, representing the
     number of characters examined since the last delimiter.
```

```

```

7

```cobol

```cobol

```cobol
     ID-P is updated to 21, the total length of the sending field + 1; ID-T is updated to 5, the number of
     fields acted upon + 1. Since there are no unexamined characters in the ID-SEND, the OVERFLOW EXIT
     is not taken.

                                                                                                               Procedure Division 455
```

```

```

UNSTRING Statement Example

The following example illustrates some of the considerations that apply to the UNSTRING statement.

In the Data Division, the user has defined the following input record to be acted upon by the UNSTRING
statement:

01 INV-RCD.            PIC XX.

```cobol

```cobol

```cobol
     05 CONTROL-CHARS  PIC X(20).
     05 ITEM-INDENT    PIC X.
     05 FILLER         PIC X(10).
     05 INV-CODE       PIC X.
     05 FILLER         PIC 9(6).
     05 NO-UNITS       PIC X.
     05 FILLER         PIC 99999.
     05 PRICE-PER-M    PIC X.
     05 FILLER         PIC 9(6).99.
     05 RTL-AMT
```

```

```

The next two records are defined as receiving fields for the UNSTRING statement. DISPLAY-REC is to be
used for printed output. WORK-REC is to be used for further internal processing.

01 DISPLAY-REC

05 INV-NO            PIC X(6).

05 FILLER            PIC X VALUE SPACE

05 ITEM-NAME PIC X(20).

05 FILLER            PIC X VALUE SPACE

05 DISPLAY-DOLS PIC 9(6).

01 WORK-REC          PIC 9(6).

```cobol

```cobol

```cobol
     05 M-UNITS      PIC 9(6).
     05 FIELD-A
     05 WK-PRICE     PIC 9999V99.
          REDEFINES  PIC X(3).
          FIELD-A
     05 INV-CLASS
```

```

```

The user has also defined the following fields for use as control fields in the UNSTRING statement.

01 DBY-1               PIC X, VALUE IS ".".
01 CTR-1               PIC 99, VALUE IS ZERO.
01 CTR-2               PIC 99, VALUE IS ZERO.
01 CTR-3               PIC 99, VALUE IS ZERO.
01 CTR-4               PIC 99, VALUE IS ZERO.
01 DLTR-1              PIC X.
01 DLTR-2              PIC X.
01 CHAR-CT             PIC 99, VALUE IS 3.
01 FLDS-FILLED         PIC 99, VALUE IS ZERO.

In the Procedure Division, the user writes the following UNSTRING statement to move subfields of
INV-RCD to the subfields of DISPLAY-REC and WORK-REC:

UNSTRING INV-RCD
 DELIMITED BY ALL SPACES

```cobol

```cobol

```cobol
     OR "/"
     OR DBY-1
```

```

```

 INTO ITEM-NAME COUNT IN CTR-1,
 INV-NO DELIMITER IN DLTR-1

```cobol

```cobol

```cobol
     COUNT IN CTR-2,
```

```

```

 INV-CLASS,
 M-UNITS COUNT IN CTR-3,
 DISPLAY-DOLS DELIMITER IN DLTR-2

```cobol

```cobol

```cobol
     COUNT IN CTR-4
```

```

```

 WITH POINTER CHAR-CT
 TALLYING IN FLDS-FILLED
 ON OVERFLOW

```cobol

```cobol

```cobol
     GO TO UNSTRING-COMPLETE.
```

```

```

Before the UNSTRING statement is issued, the user places the value 3 in the CHAR-CT (the pointer item),
so as not to work with the two control characters at the beginning of INV-RCD. In DBY-1, a period is
placed for use as a delimiter, and in FLDS-FILLED (the tallying item) the value 0 is placed. The following
data is then read into INV-RCD as shown in Figure 27 on page 457.

Column

1       10          20      30          40        50       60

ZYFOUR-PENNY-NAILS      707890/BBA 475120 00122 000379.50

Figure 27. UNSTRING Statement Example-Input Data

When the UNSTRING statement is executed, the following actions take place:

1. Positions 3 through 18 (FOUR-PENNY-NAILS) of INV-RCD are placed in ITEM-NAME, left-justified

```cobol

```cobol

```cobol
    within the area, and the unused character positions are padded with spaces. The value 16 is placed in
    CTR-1.
```

```

```

2. Because ALL SPACES is specified as a delimiter, the five contiguous SPACE characters are considered

```cobol

```cobol

```cobol
    to be one occurrence of the delimiter.
```

```

```

3. Positions 24 through 29 (707890) are placed in INV-NO. The delimiter character / is placed in DLTR-1,

```cobol

```cobol

```cobol
    and the value 6 is placed in CTR-2.
```

```

```

4. Positions 31 through 33 are placed in INV-CLASS. The delimiter is a SPACE, but because no field has

```cobol

```cobol

```cobol
    been defined as a receiving area for delimiters, the SPACE is merely bypassed.
```

```

```

5. Positions 35 through 40 (475120) are examined and are placed in M-UNITS. The delimiter is a SPACE,

```cobol

```cobol

```cobol
    but because no receiving field has been defined as a receiving area for delimiters, the SPACE is
    bypassed. The value 6 is placed in CTR-3.
```

```

```

6. Positions 42 through 46 (00122) are placed in FIELD-A and right-justified within the area. The high-

```cobol

```cobol

```cobol
    order digit position is filled with a 0 (zero). The delimiter is a SPACE, but because no field has been
    defined as a receiving area for delimiters, the SPACE is bypassed.
```

```

```

7. Positions 48 through 53 (000379) are placed in DISPLAY-DOLS. The period delimiter character is

```cobol

```cobol

```cobol
    placed in DLTR-2, and the value 6 is placed in CTR-4.
```

```

```

8. Because all receiving fields have been acted upon and two characters of data in INV-RCD have

```cobol

```cobol

```cobol
    not been examined, the ON OVERFLOW exit is taken, and execution of the UNSTRING statement is
    completed.
```

```

```

At the end of execution of the UNSTRING statement, DISPLAY-REC contains the following data:

   707890 FOUR-PENNY-NAILS      000379

WORK-REC contains the following data:


```cobol

```cobol

```cobol
       475120000122BBA
```

```

```

CHAR-CT (the pointer field) contains the value 55, and FLD-FILLED (the tallying field) contains the value
6.

Note: One UNSTRING statement can be written instead of a series of MOVE statements.

WRITE Statement


```cobol

```cobol

```cobol
         The WRITE statement releases a record for an output or input/output file.

         When the WRITE statement is executed, the associated indexed or relative file must be open in OUTPUT,
         I-O, or EXTEND mode. The associated sequential file must be open in OUTPUT or EXTEND (device types
         TAPEFILE, DISK, or DATABASE) mode.
```

```

```

> **IBM Extension**

```cobol

```cobol

```cobol
          Format 3 - FORMATFILE
          Format 4 - TRANSACTION (Nonsubfile)

                                                               Procedure Division 457
          Format 5 - TRANSACTION (Subfile)
```

```

```

> **End of IBM Extension**
```cobol

```cobol

```cobol
      Sequential Files

         The ADVANCING and END-OF-PAGE phrases control the vertical positioning of each line on a printed
         page. If the printed page is held on an intermediate device (a disk, for example), the format may appear
         different than the expected output when it is edited or browsed.
         Note: The ADVANCING PAGE and END-OF-PAGE phrases must not both be specified in a single WRITE
         statement.
         When an attempt is made to write beyond the externally defined boundaries of the file, the processing
         of the WRITE statement is unsuccessful and an EXCEPTION/ERROR condition exists. The contents of
         record-name are unaffected. Processing then follows the rules for error handling as described under "USE
         Statement Programming Notes" on page 566.
         For sequential files on device type TAPEFILE or DISKETTE, when end-of-volume is recognized for a
         multivolume OUTPUT file, the WRITE statement processes the following operations in order:
         1. The standard ending volume label procedure is run.
         2. A volume switch occurs.
         3. The standard beginning volume label procedure is run.
         No indication that an end-of-volume has occurred is returned to the program.
```

```

```

WRITE Statement - Format 1 - Sequential Files


```cobol

```cobol

```cobol
     WRITE record-name-1
                                                      FROM identifier-1
```

```

```

BEFORE                           ADVANCING                               identifier-2            LINE
 AFTER                                                                    integer-1              LINES


```cobol

```cobol

```cobol
                                                                         mnemonic-name-1

                                                                                       PAGE
```

```

```

NULL-MAP 1                            identifier-9

```cobol

```cobol

```cobol
                             IS

                      END-OF-PAGE                   imperative-statement-1
```

```

```

AT                               EOP

NOT                              END-OF-PAGE                             imperative-statement-2

```cobol

```cobol

```cobol
                  AT                    EOP

                     END-WRITE
```

```

```

Notes:

```cobol

```cobol

```cobol
    1 IBM Extension.
```

```

```

record-name-1

```cobol

```cobol

```cobol
     Must be defined in a Data Division FD entry. Record-name-1 may be qualified. It must not be
     associated with a sort or merge file.

     You must ensure that the size of an OCCURS DEPENDING ON (ODO) array has been set to a valid
     numeric value before doing a WRITE of a record containing the ODO array.
```

```

```

> **IBM Extension**

```cobol

```cobol

```cobol
     Record-name-1 can be a floating-point data item.
```

```

```

> **End of IBM Extension**
FROM


```cobol

```cobol

```cobol
     When FROM is specified, the result is the same as:

        MOVE identifier-1 TO record-name-1
        WRITE record-name-1

     The move is performed according to the rules of the MOVE statement, without the CORRESPONDING
     phrase.

     After the WRITE statement is executed, the information is still available in identifier-1, even though it
     may not be in record-name-1. (See "INTO/FROM Identifier Phrase" on page 260.)

                                                                                                        Procedure Division 459
```

```

```

identifier-1

```cobol

```cobol

```cobol
     Must be an alphanumeric or numeric-edited data item. Data is transferred from this field to the
     receiving fields.
```

```

```

Identifier-1 can be the name of an alphanumeric or DBCS function identifier.
> **IBM Extension**
Identifier-1 can be a floating-point or date-time data item.
> **End of IBM Extension**
END-OF-PAGE Phrase

When this phrase is specified (and the FD entry for this file contains a LINAGE clause), and the logical
end of the printed page is reached during execution of the WRITE statement, the imperative-statement is
executed.

If an END-OF-PAGE condition does not exist after the processing of a WRITE statement with the NOT AT
END-OF-PAGE phrase, control transfers to the imperative statement associated with that phrase.

Special Considerations for Printer Files

The keywords END-OF-PAGE and EOP are equivalent. When the END-OF-PAGE phrase is specified, the FD
entry for this file must contain a LINAGE clause. When END-OF-PAGE is specified, and an END-OF-PAGE
condition exists after the processing of the WRITE statement, the END-OF-PAGE imperative-statement
is processed. The logical end of the printed page is specified in the LINAGE clause associated with
record-name.

An END-OF-PAGE condition for a printer file is reached when the processing of a WRITE statement
for that file causes printing or spacing within the footing area of a page body. This occurs when the
processing of such a WRITE statement causes the value in the LINAGE-COUNTER to equal or exceed the
value specified in the WITH FOOTING phrase of the LINAGE clause. The WRITE statement is processed,
and then the END-OF-PAGE imperative statement is processed, if coded.

An automatic page overflow condition is reached whenever the processing of any WRITE statement with
or without the END-OF-PAGE phrase cannot be completely processed within the current page body. This
occurs when a processed WRITE statement would cause the value in the LINAGE-COUNTER to exceed the
number of lines for the page body specified in the LINAGE clause. In this case, the line is printed before or
after (depending on the option specified) the device is repositioned to the first printable line on the next
logical page, as specified in the LINAGE clause.

If the END-OF-PAGE phrase is specified, the END-OF-PAGE imperative-statement is then processed. The
END-OF-PAGE condition and automatic page overflow condition occur simultaneously in the following
cases:

 When the WITH FOOTING phrase of the LINAGE clause is not specified. This results in no distinction
  between the END-OF-PAGE condition and the page overflow condition. No footing information can be
  printed at the bottom of a logical page when the FOOTING phrase is not specified.

 When the WITH FOOTING phrase is specified, but the processing of a WRITE statement would cause
  the LINAGE-COUNTER to exceed both the footing value and the page body value specified in the
  LINAGE clause.


```cobol

```cobol

```cobol
                                                                                                               Procedure Division 461
```

```

```

The keywords END-OF-PAGE and EOP are equivalent.

Note: The phrases ADVANCING PAGE and END-OF-PAGE must not both be specified in a single WRITE
statement.

Special Considerations for FORMATFILEs

The keywords END-OF-PAGE and EOP are equivalent. When the END-OF-PAGE phrase is specified, and
an EOP condition exists after the processing of the WRITE statement for the FORMATFILE file, the
END-OF-PAGE imperative statement is processed. An EOP condition for a FORMATFILE file occurs when
the logical end of page is reached during the processing of a WRITE statement for that file. The logical end
of the printed page is specified in the overflow line number parameter of the CRTPRTF command or the
OVRPRTF command.

END-WRITE Phrase

This explicit scope terminator serves to delimit the scope of the WRITE statement. END-WRITE permits
a conditional WRITE statement to be nested in another conditional statement. END-WRITE may also be
used with an imperative WRITE statement.

For more information, see "Delimited Scope Statements" on page 252.

Multivolume Files

When end-of-volume is recognized for a multivolume OUTPUT file (tape or sequential direct-access file),
the WRITE statement performs the following operations:

 The standard ending volume label procedure
 A volume switch
 The standard beginning volume label procedure.

Indexed and Relative Files

WRITE - Format 2 - Indexed and Relative Files


```cobol

```cobol

```cobol
     WRITE record-name-1
                                                      FROM identifier-1

        FORMAT 1                                identifier-2
                                  IS              literal-1

        NULL-KEY-MAP 1                          identifier-8
                                            IS

        NULL-MAP 1                              identifier-9
                                     IS

        INVALID                                 imperative-statement-1

                     KEY

        NOT INVALID                                    imperative-statement-2  END-WRITE
                                      KEY
```

```

```

Notes:


```cobol

```cobol

```cobol
    1 IBM Extension
```

```

```

record-name-1

```cobol

```cobol

```cobol
     Must be defined in a Data Division FD entry. Record-name-1 may be qualified. It must not be
     associated with a sort or merge file.

     You must ensure that the size of an OCCURS DEPENDING ON (ODO) array has been set to a valid
     numeric value before doing a WRITE of a record containing the ODO array.

     In the case of relative files, only, the number of character positions in record-name-1 must equal the
     number of character positions in the record being replaced. It must not be associated with a sort or
     merge file.
```

```

```

FROM

```cobol

```cobol

```cobol
     When FROM is specified, the result is the same as:

        MOVE identifier-1 TO record-name-1
        WRITE record-name-1

     After the WRITE statement is executed, the information is still available in identifier-1, even though it
     may not be in record-name-1. (See "INTO/FROM Identifier Phrase" on page 260.)
```

```

```

identifier-1

```cobol

```cobol

```cobol
     Must be an alphanumeric or numeric-edited data item. Data is transferred from this field to the
     receiving fields.

     Record-name-1 and identifier-1 cannot both refer to the same storage area.

     Identifier-1 can be the name of an alphanumeric or DBCS function identifier.
```

```

```

Considerations When Writing Indexed Files

Before the WRITE statement is executed, you must set the prime record key (the RECORD KEY data item,
as defined in the File-Control entry) to the desired value. When the WRITE statement is processed, the
system releases the record.
> **IBM Extension**
If the DUPLICATES phrase is specified, record key values for a format need not be unique (see "RECORD
KEY Clause" on page 115). In this case, the system stores the records so that later sequential access to
the records allows retrieval in the order specified in DDS.
> **End of IBM Extension**
> **IBM Extension**

```cobol

```cobol

```cobol
       NULL-KEY-MAP IS Phrase

         Refer to the description supplied for this phrase on page NULL-KEY-MAP IS Phrase.
```

```

```

> **End of IBM Extension**
```cobol

```cobol

```cobol
       INVALID KEY Phrase

         The INVALID KEY phrase must be specified if an explicit or implicit EXCEPTION/ERROR procedure is not
         specified for this file.

         When an attempt is made to write beyond the externally defined boundaries of the file, WRITE statement
         execution is unsuccessful and an EXCEPTION/ERROR condition exists.

         For Relative files in Random or Dynamic access mode, an INVALID KEY condition exists when RELATIVE
         KEY specifies a record that already contains data.

         For Indexed files in Random or Dynamic access mode, an INVALID KEY condition exists when the value of
         the key field in the record area equals that of an already existing record and DUPLICATES are not allowed.

         For Indexed files in Sequential access mode, an INVALID KEY condition exists when the values of the
         primary record keys of successive records are not in ascending order.
```

```

```

> **IBM Extension**
For a file that allows duplicate keys, the INVALID KEY condition exists only if the value of the record key is
less than that for the previous record.
> **End of IBM Extension**
> **IBM Extension**
TRANSACTION (Nonsubfile)

WRITE - Format 4 - TRANSACTION (Nonsubfile)

WRITE record-name-1                                           FORMAT


```cobol

```cobol

```cobol
                               FROM identifier-1                                 IS
```

```

```

identifier-2                   TERMINAL                            identifier-3
  literal-1                                               IS         literal-2

STARTING                                   LINE               identifier-4

```cobol

```cobol

```cobol
                           AT                                   literal-3
```

```

```

Rolling Phrase                           INDICATOR                                  identifier-8

```cobol

```cobol

```cobol
                                         INDICATORS                 IS
                                                                   ARE
                                             INDIC
```

```

```

END-WRITE

Rolling Phrase

BEFORE          ROLLING                              identifier-5

```cobol

```cobol

```cobol
                                                        literal-4
```

```

```

AFTER                               LINES                                       THROUGH

```cobol

```cobol

```cobol
                                     LINE        identifier-7                       THRU
```

```

```

identifier-6                                       literal-6
  literal-5                      UP                                         LINES

```cobol

```cobol

```cobol
                               DOWN                                         LINE
```

```

```

FORMAT Phrase

Literal-1 or identifier-2 specifies the name of the record format to be written. Literal-1, if specified, must
be nonnumeric, uppercase, and 10 characters or less in length. Identifier-2, if specified, must refer to
an alphanumeric data item, 10 characters or less in length. If identifier-2 contains blanks, the WRITE
statement is executed as if the FORMAT phrase were omitted.

TERMINAL Phrase
The TERMINAL phrase specifies the program devices to which the output record is to be sent.
The contents of literal-2 or identifier-3 must be the name of a program device previously acquired, either
implicitly or explicitly, by the file. Literal-2, if specified, must be nonnumeric and 10 characters or less in
length. Identifier-3, if specified, must refer to an alphanumeric data item, 10 characters or less in length.
A value of blanks is treated as if the TERMINAL phrase was omitted.
If only a single program device was acquired by the TRANSACTION file, the TERMINAL phrase can be
omitted. That program device is always used for the WRITE.
If the TERMINAL phrase is omitted for a WRITE operation to a TRANSACTION file that has acquired
multiple program devices, the default program device is used.

STARTING Phrase
The STARTING phrase specifies the starting line number for the record formats that use the variable
starting line keyword. This phrase is only valid for display devices.
The actual line number on which a field begins can be determined from the following equation:

  Actual-line = Start-line + DDS Start-line - 1

Where:
 Actual-line is the actual line number
 Start-line is the starting line number specified in the program
 DDS Start-line is the line number specified in positions 39 through 41 of the Data Description

  Specifications form.
The write is successful if:
 The result of the above equation is positive and less than or equal to the number of lines on the

  workstation screen.
 The value specified for the STARTING phrase is 0. In this case, a value of 1 is assumed.
The write is unsuccessful and the program terminates if:
 The result of the above equation is greater than the number of lines on the workstation screen.
 The value specified for the STARTING phrase is negative.
If the value specified for the STARTING phrase is within the screen area, any fields outside of the screen
area are ignored.
Literal-3 of the STARTING phrase must be a numeric literal. Identifier-4 must be an elementary numeric
item.
To use the STARTING phrase, the DDS record level keyword SLNO(*VAR) must be specified for the format
being written. If the record format does not specify this keyword, the STARTING phrase is ignored at
execution time.
The DDS keyword CLRL also affects the STARTING phrase. CLRL controls how much of the screen is
cleared when the WRITE statement is executed.
For further information on SLNO(*VAR) and CLRL, see the Db2 for i section of the Database and File
Systems category in the IBM i Information Center at this Web site - http://www.ibm.com/systems/i/
infocenter/.

ROLLING Phrase
The ROLLING phrase allows you to move lines displayed on the workstation screen. All or some of the
lines on the screen can be rolled up or down. The lines vacated by the rolled lines are cleared, and can
have another screen format written into them. This phrase is only valid for display devices.


```cobol

```cobol

```cobol
                                                                                                               Procedure Division 467
         ROLLING is specified in the WRITE statement that is writing a new format to the workstation screen. You
         must specify whether the write is before or after the roll, the range of lines you want to roll, how many
         lines you want to roll these lines, and whether the roll operation is up or down.

         After lines are rolled, the fields on these lines retain their DDS display attributes, for example, underlining,
         but lose their DDS usage attributes, for example, input-capability. Fields on lines that are written and then
         rolled (BEFORE ROLLING phrase) also lose their usage attributes.

         If any part of a format is rolled, the entire format loses its usage attributes. If more than one format exists,
         only the rolled formats lose their usage attributes.

         When you specify the ROLLING phrase, the following general rules apply.

          The DDS record level keyword ALWROL must be specified for every record format written in a WRITE
           statement containing the ROLLING phrase.

          Other DDS keywords mutually exclusive with the ALWROL keyword must not be used.
          Either of the DDS keywords, CLRL or OVERLAY, must be specified for a record format that is to be written

           and rolled to prevent the display screen from being cleared when that record format is written.
          All the identifiers and literals must represent positive integer values.
          The roll starting line number (identifier-5 or literal-4) must not exceed the ending line number

           (identifier-6 or literal-5).
          The contents of lines that are rolled outside of the window specified by the starting and ending line

           numbers disappear.

         For more information, see the Db2 for i section of the Database and File Systems category in the IBM i
         Information Center at this Web site - http://www.ibm.com/systems/i/infocenter/.

         INDICATORS Phrase

         Specifies which indicators are to be used when a data record is written. Indicators can be used to pass
         information about the data record and how it was entered into the program.

         For detailed information on the INDICATORS phrase, refer to Using Indicators with Transaction Files in the
         IBM Rational Development Studio for i: ILE COBOL Programmer's Guide.

         Identifier-8 must be either an elementary Boolean data item specified without the OCCURS clause or a
         group item that has elementary Boolean data items subordinate to it.

         Figure 28 on page 469 shows an example of rolling. An initial screen format, FMT1 is written on the
         work station screen. The program processes this screen format and is now ready to write the next screen
         format, FMT2, to the workstation screen. Part of FMT1 is rolled down 2 lines before FMT2 is written to the
         workstation screen.

         Execution of the following WRITE statement causes part of FMT1 to be rolled down 2 lines, and FMT2 to
         be written to the workstation screen:

                   WRITE SCREENREC FORMAT "FMT2"
                    AFTER ROLLING LINES 14 THROUGH 20
                    DOWN 2 LINES

         When this WRITE statement is executed, the following steps occur:

         1. The contents of lines 14 through 20 are rolled down 2 lines.

              a. The contents of lines 14 through 18 now appear on lines 16 through 20.
              b. The contents of lines 14 and 15 are vacated and cleared.
              c. The contents of lines 19 and 20 are rolled outside the window and disappear.
         2. After the rolling operation takes place, FMT2 is written to the workstation screen.

              a. Part of FMT2 is written to the area vacated by the roll operation.
              b. Part of FMT2 is written over the data left from FMT1.
```

```

```

3. When the contents of the workstation screen are returned to the program by a READ statement, only
   the input capable fields of FMT2 are returned.

DISPLAY BEFORE PROCESSING THE WRITE STATEMENT


```cobol

```cobol

```cobol
           UPDATE CUSTOMER ORDER RECORD                                     Line 3
```

```

```

TO END THIS JOB, PRESS F7                                                   Line 8
ENTER YOUR OPERATOR NUMBER:                                                 Line 13

```cobol

```cobol

```cobol
                                                                            Line 14
```

```

```

ENTER CUSTOMER NUMBER:                                                      Line 15
PRESS F3 TO DISPLAY OPTION MENU                                             Line 17


```cobol

```cobol

```cobol
                                                                            Line 20

                                                                                     These seven lines
                                                                                     of FMT2 will be
                                                                                     rolled down 2 lines.
```

```

```

DISPLAY AFTER PROCESSING THE WRITE STATEMENT


```cobol

```cobol

```cobol
                                              UPDATE CUSTOMER ORDER RECORD  Line 3
                                  TO END THIS JOB, PRESS F7
                                  ITEM NUMBER ORDERED:                      Line 8
                                  QUANTITY ORDERED:
                                  ENTER CUSTOMER NUMBER: XXXXX              Line 12
                                  PRESS F3 TO DISPLAY OPTION MENU           Line 14
```

```

```

Figure 28. Example of ROLLING Operation                                     Line 17

```cobol

```cobol

```cobol
                                                    End of IBM Extension    Line 19
```

```

```

> **IBM Extension**

```cobol

```cobol

```cobol
                                                                                             These three lines of
```

```

```

TRANSACTION (Subfile)                                                                        FMT2 have been

```cobol

```cobol

```cobol
                                                                                             written over the
                                                                                             previous lines.

                                                                                     Procedure Division 469
```

```

```

WRITE Statement - Format 5 - TRANSACTION (Subfile)

WRITE SUBFILE record-name-1                                             FORMAT


```cobol

```cobol

```cobol
                                         FROM identifier-1                            IS
```

```

```

identifier-2       TERMINAL                                             identifier-3
  literal-1                                   IS                          literal-2

INDICATOR                                                 identifier-4
INDICATORS                                IS

```cobol

```cobol

```cobol
                                         ARE
    INDIC
```

```

```

INVALID                                  imperative-statement-1


```cobol

```cobol

```cobol
              KEY
```

```

```

NOT INVALID                         imperative-statement-2                            END-WRITE

```cobol

```cobol

```cobol
                   KEY
```

```

```

Format 5 can only be used for display devices. If the subfile form of the WRITE statement is used for any
other type of device, the WRITE operation fails and a file status of 90 is set.

If the format is a subfile record and SUBFILE is specified, the RELATIVE KEY clause must be specified on
the SELECT clause for the file being written. The record written to the subfile is the record in the subfile
identified by the format name that has a relative record number equal to the value of the RELATIVE KEY
data item.

INDICATORS Phrase

Specifies which indicators are to be used when a data record is written. Indicators can be used to pass
information about the data record and how it was entered into the program.

For detailed information on the INDICATORS phrase, refer to Using Indicators with Transaction Files in the
IBM Rational Development Studio for i: ILE COBOL Programmer's Guide.

Identifier-4 must be either an elementary Boolean data item specified without the OCCURS clause or a
group item that has elementary Boolean data items subordinate to it.

TERMINAL Phrase

See Format 4 for general considerations concerning the TERMINAL phrase.

The TERMINAL phrase specifies which program device's subfile is to have a record written to it. If the
TERMINAL phrase is specified, literal-2 or identifier-3 must refer to a workstation associated with the
TRANSACTION file. If literal-2 or identifier-3 contains a value of blanks, the TERMINAL phrase is treated
as if it was not specified. The workstation specified by the TERMINAL phrase must have been acquired,
either explicitly or implicitly.

If the TERMINAL phrase is omitted, the subfile used is the subfile associated with the default program
device.

INVALID KEY Phrase

The INVALID KEY condition exists if a record is already in the subfile with that record number, or if
the relative record number specified is greater than the maximum allowable subfile record number. The
INVALID KEY phrase should be specified in the WRITE SUBFILE statement for all files for which an
appropriate USE procedure is not specified.


```cobol

```cobol

```cobol
         NOT INVALID KEY Phrase
         This phrase allows you to specify procedures that will be performed when an invalid key condition does
         not exist for the statement that is used.

         END-WRITE Phrase
         This explicit scope terminator serves to delimit the scope of the WRITE statement. END-WRITE permits
         a conditional WRITE statement to be nested in another conditional statement. END-WRITE may also be
         used with an imperative WRITE statement.
         For more information, see "Delimited Scope Statements" on page 252.
```

```

```

> **End of IBM Extension**
> **IBM Extension**
XML PARSE Statement


```cobol

```cobol

```cobol
         The XML PARSE statement is the ILE COBOL language interface to the high-speed XML parser that is part
         of the COBOL run time. The XML PARSE statement parses an XML document into its individual pieces and
         passes each piece, one at a time, to a user-written processing procedure.

         XML Parse Statement - Format 1

                XML PARSE identifier-1 PROCESSING PROCEDURE
                                                                                                                          IS
```

```

```

procedure-name-1


```cobol

```cobol

```cobol
                  THROUGH                procedure-name-2
                     THRU

                EXCEPTION imperative-statement-1
```

```

```

ON

NOT               EXCEPTION               imperative-statement-2  END-XML

```cobol

```cobol

```cobol
                                         PROCESSING PROCEDURE       IS
     ON
```

```

```

XML Parse Statement - Format 2


```cobol

```cobol

```cobol
     XML PARSE FILE-STREAM identifier-2
```

```

```

procedure-name-1


```cobol

```cobol

```cobol
                  THROUGH                procedure-name-2
                     THRU

                EXCEPTION imperative-statement-1
```

```

```

ON

NOT               EXCEPTION              imperative-statement-2   END-XML


```cobol

```cobol

```cobol
     ON

                                                                  Procedure Division 477
         identifier-1
              Must be an alphanumeric or national data item that contains the XML document character stream.
              Identifier-1 cannot be a function-identifier.

              If identifier-1 is alphanumeric, its contents must be encoded using one of the single-byte character
              sets listed under "Coded character sets for XML documents" on page 480. EBCDIC XML documents
              that do not contain an encoding declaration are parsed with the coded character set of the source
              member.

              If identifier-1 is national, its contents must be encoded using the UCS-2 CCSID specified on the
              National CCSID compiler option or the NTLCCSID PROCESS option.

         identifier-2
              Identifier-2 must be an alphanumeric data item containing the absolute or relative path name of the
              stream file that contains the XML document. An absolute name starts with "/", for example "/u/user1/
              myxml". A relative path name does not start with "/", so this will be concatenated with the current
              directory. XML documents, including ASCII XML documents, located in the specified stream file that
              do not contain an encoding declaration are parsed with the coded character set of the stream file.

         PROCESSING PROCEDURE phrase
              Specifies the name of a procedure to handle the various events that the XML parser generates.

         procedure-name-1
              Specifies the first or only section or paragraph in the processing procedure.

         procedure-name-2
              Specifies the last section or paragraph in the processing procedure.

              The processing procedure consists of the statements at which XML events are handled. The range of
              the processing procedure also includes all statements executed by CALL, EXIT, GO TO, GOBACK, and
              PERFORM statements in the range of the processing procedure.

              The processing procedure must not directly execute an XML PARSE statement. However, if the
              processing procedure passes control to an outermost program by using a CALL statement, the target
              program can execute the same or a different XML PARSE statement. A program executing on multiple
              threads can execute the same XML statement or different XML statements simultaneously.

              The compiler inserts a return mechanism after the last statement in the processing procedure. The
              processing procedure can terminate the run unit with a STOP RUN statement. It must not attempt to
              return to the parser with a GOBACK or EXIT PROGRAM statement.

              For more details about the processing procedure, see "Control flow" on page 479 and "Processing
              procedures" on page 480.

         ON EXCEPTION
              The ON EXCEPTION phrase specifies imperative statements that are executed when the XML PARSE
              statement raises an exception condition.

              An exception condition occurs when the XML parser detects an error in processing the XML document.
              The parser first signals an exception XML event by passing control to the processing procedure with
              special register XML-EVENT set to contain 'EXCEPTION'. The parser provides a numeric error code in
              special register XML-CODE, as detailed in the ILE COBOL Programmer's Guide.

              An exception condition also occurs if the processing procedure deliberately terminates parsing by
              setting XML-CODE to -1 before returning to the parser from any normal XML event. In this case, the
              parser does not signal an EXCEPTION XML event.

              If the ON EXCEPTION phrase is specified, the parser then transfers control to imperative-
              statement-1. If the ON EXCEPTION phrase is not specified, the NOT ON EXCEPTION phrase, if any, is
              ignored, and control is transferred to the end of the XML PARSE statement.

              If the XML processing procedure handles the exception XML event and sets XML-CODE to zero
              before returning control to the parser, the exception condition no longer exists. If no other
              unhandled exceptions occur prior to the termination of the parser, control is transferred to imperative-
              statement-2 of the NOT ON EXCEPTION phrase, if specified.
```

```

```

NOT ON EXCEPTION

```cobol

```cobol

```cobol
     The NOT ON EXCEPTION phrase specifies imperative statements that are executed when no
     exception condition exists at the termination of XML PARSE processing.

     If an exception condition does not exist at termination of XML PARSE processing, control is transferred
     to imperative-statement-2 of the NOT ON EXCEPTION phrase, if specified. If the NOT ON EXCEPTION
     phrase is not specified, control is transferred to the end of the XML PARSE statement. The ON
     EXCEPTION phrase, if specified, is ignored.

     Special register XML-CODE contains zero after execution of the XML PARSE statement.
```

```

```

END-XML phrase

```cobol

```cobol

```cobol
     This explicit scope terminator serves to delimit the scope of the XML PARSE statement. END-XML
     permits a conditional XML PARSE statement to be nested in another conditional statement. END-XML
     can also be used with an XML PARSE statement that does not specify either the ON EXCEPTION or the
     NOT ON EXCEPTION phrase.
```

```

```

Control flow

When the XML parser receives control from an XML PARSE statement, the parser analyzes the XML
document and transfers control to procedure-name-1 at the following points in the process:

 The start of the parsing process
 When a document fragment is found
 When the parser detects an error in parsing the XML document
 The end of processing the XML document

Control returns to the XML parser when the end of the processing procedure is reached.

The exchange of control between the parser and the processing procedure continues until either:

 The entire XML document has been parsed, ending with the END-OF-DOCUMENT event.
 The parser detects an exception and the processing procedure does not reset special register XML-

  CODE to zero prior to returning to the parser.
 The processing procedure terminates parsing deliberately by setting XML-CODE to -1 prior to returning

  to the parser.

Then, the parser terminates and returns control to the XML PARSE statement with the XML-CODE special
register containing the most recent value set by the parser or the processing procedure.

For each XML event passed to the processing procedure, the XML-CODE, XML-EVENT, and XML-TEXT
or XML-NTEXT special registers contain information about the particular event. The content of the XML-
CODE special register is defined during and after execution of an XML PARSE statement. The contents of
all other XML special registers is undefined outside the range of the processing procedure.

For normal events, special register XML-CODE contains zero when the processing procedure receives
control. For EXCEPTION events, XML-CODE contains one of the XML exception codes specified in the
ILE COBOL Programmer's Guide. Special register XML-EVENT is set to the event name, such as 'START-OF-
DOCUMENT'. Either XML-TEXT or XML-NTEXT contains the piece of the document corresponding with the
event, as described in XML-EVENT.

For more information about the XML special registers, see Special registers.

For all kinds of XML events, if XML-CODE is not zero when the processing procedure returns control to
the parser, the parser terminates without a further EXCEPTION event. Setting XML-CODE to -1 before
returning to the parser from the processing procedure for an event other than EXCEPTION forces
the parser to terminate with a user-initiated exception condition. For some EXCEPTION events, the
processing procedure can set XML-CODE to zero to force the parser to continue, although subsequent
results are unpredictable. When XML-CODE is zero, parsing continues until the entire XML document has
been parsed or an unhandled exception condition occurs.

During parsing, the program that specified the XML PARSE statement must not be called recursively.


```cobol

```cobol

```cobol
                                                                                                               Procedure Division 479
```

```

```

The XML PARSE statement must not be specified in a nested program, although the XML special registers
may be referenced in nested programs.

For more information about the EXCEPTION event and exception processing, see the ILE COBOL
Programmer's Guide.

Processing procedures

Keep in mind the following when coding your processing procedures:

 An XML processing procedure must not contain any EXIT PROGRAM or GOBACK statements.
 You can use ALTER, GO TO, and PERFORM statements in the processing procedure to transfer control

  to procedure-names outside the processing procedure. However, control must return to the processing
  procedure after a GO TO or PERFORM statement.
 A processing procedure can contain a CALL statement. The target program can contain an XML PARSE
  statement.

The ILE COBOL Programmer's Guide provides details on using the XML PARSE statement and processing
procedures.

Coded character sets for XML documents

XML PARSE supports XML documents in national data items, in alphanumeric data items, and in IFS
files with UCS-2 and single byte CCSIDs. Documents in national data items must be encoded using the
Unicode UCS-2 CCSID specified on the National CCSID compiler option or the NTLCCSID PROCESS option.
Documents in alphanumeric data items must be encoded using one of the explicitly supported single-byte
EBCDIC CCSIDs shown in Supported EBCDIC CCSIDs for XML documents (Table 36 on page 480) or one
of the ASCII CCSIDs shown in Supported ASCII CCSIDs for XML documents (Table 37 on page 480).

Table 36. Supported EBCDIC CCSIDs for XML documents

CCSID      Description

1140, 37   USA, Canada, etc. Euro Country Extended CCSID (ECECP), Country Extended

```cobol

```cobol

```cobol
           CCSID
```

```

```

1141, 273  Austria, Germany ECECP, CECP

1142, 277  Denmark, Norway ECECP, CECP

1143, 278  Finland, Sweden ECECP, CECP

1144, 280  Italy ECECP, CECP

1145, 284  Spain, Latin America (Spanish) ECECP, CECP

1146, 285  UK ECECP, CECP

1147, 297  France ECECP, CECP

1148, 500  International ECECP, CECP

1149, 871  Iceland ECECP, CECP

Table 37. Supported ASCII CCSIDs for XML documents

CCSID      Description

813        ISO 8859-7 Greek / Latin

819        ISO 8859-1 Latin 1 / Open Systems

920        ISO 8859-9 Latin 5 (ECMA-128, Turkey TS-5881)

When you parse ASCII XML documents, the document fragments passed to the processing procedure
in special register XML-TEXT are encoded in ASCII. Because ILE COBOL operations such as move and
comparison rely on EBCDIC encoding or on national characters for proper operation, you must convert the
document fragments before using them. To do this when the XML document is in a COBOL program, first
convert from the ASCII CCSID of the XML document to national characters using the MOVE statement.
Then, if necessary, convert the result from national characters to EBCDIC using the MOVE statement.

XML documents in a COBOL program encoded in other CCSIDs can be parsed by converting them to
national characters using the MOVE statement. The individual pieces of document text passed to the
processing procedure in special register XML-NTEXT can then be converted back to the original CCSID as
necessary, using the MOVE statement.

When the XML document is in an IFS file, use the copy object (CPY) command to do the CCSID conversion.
To make it easier to work with document fragments returned from the parser, it is recommended that you
do the following before you use the document in an XML PARSE:

1. Characters preceding the '<' tag at the start of each xml record should be removed.
2. The end of each line in the IFS file must have only a CR (carriage return) and not a LF (line feed).
3. Convert XML documents to the UCS-2 CCSID specified on the National CCSID compiler option or the


```cobol

```cobol

```cobol
    NTLCCSID PROCESS option, or convert XML documents to the CCSID of the job.
```

```

```

4. Manually change the encoding declaration in the XML document to specify the document's actual


```cobol

```cobol

```cobol
    CCSID.
```

```

```

See the ILE COBOL Programmer's Guide for details on specifying the document encoding and how the
parser determines encoding.

Special Registers

 XML-CODE
 XML-EVENT
 XML-NTEXT
 XML-TEXT

XML-CODE Special Register

The XML-CODE special register is used for the following purposes:

 To communicate status between the XML parser and the processing procedure that was identified in the
  XML PARSE statement

 To indicate either that an XML GENERATE statement executed successfully or that an exception
  occurred during XML generation

The XML parser sets XML-CODE prior to transferring control to the processing procedure for each event
and at parser termination. You can reset XML-CODE prior to returning control from the processing
procedure to the XML parser.

The XML-CODE special register has the implicit definition:

01 XML-CODE PICTURE S9(9) USAGE BINARY VALUE 0.

When used in nested programs, this special register is implicitly defined with the global attribute in the
outermost program.

When the XML parser encounters an XML event, it sets XML-CODE and then passes control to the
processing procedure. For all events except an EXCEPTION event, XML-CODE contains zero when the
processing procedure receives control.

For an EXCEPTION event, the parser sets XML-CODE to an exception code indicating the nature of the
exception. Exception codes are detailed in the ILE COBOL Programmer's Guide.

You can set XML-CODE before returning to the parser, as follows:


```cobol

```cobol

```cobol
                                                                                                               Procedure Division 481
```

```

```

 To -1, after a normal event, to indicate that the parser is to terminate without causing an EXCEPTION
  event.

 To zero, after an EXCEPTION event for which continuation is allowed, to indicate that the parser is to
  continue processing. The parser will attempt to continue processing the XML document, but results are
  undefined.

If you set XML-CODE to any other value before returning to the parser, results are undefined.

When the parser returns control to the XML PARSE statement, XML-CODE contains the most recent value
set either by the parser or by the processing procedure.

At termination of an XML GENERATE statement, XML-CODE contains either zero, indicating successful
completion of XML generation, or a nonzero error code, indicating that an exception occurred during XML
generation. XML GENERATE exception codes are detailed in the ILE COBOL Programmer's Guide.

XML-EVENT Special Register

The XML-EVENT special register is used to communicate event information from the XML parser to the
processing procedure that was identified in the XML PARSE statement. Prior to passing control to the
processing procedure, the XML parser sets the XML-EVENT special register to the name of the XML event,
as described in Table 38 on page 482.

The XML-CODE special register has the implicit definition:

01 XML-EVENT USAGE DISPLAY PICTURE X(30) VALUE SPACE.

When used in nested programs, this special register is implicitly defined with the global attribute in the
outermost program.

XML-EVENT cannot be used as a receiving data item.

Table 38. Contents of XML-EVENT and XML-TEXT or XML-NTEXT special registers

XML event (content of XML-EVENT)         Content of XML-TEXT or XML-NTEXT

ATTRIBUTE-CHARACTER                      The single character corresponding with the

```cobol

```cobol

```cobol
                                         predefined entity reference in the attribute value.
```

```

```

ATTRIBUTE-CHARACTERS                     The value within quotes or apostrophes. This can

```cobol

```cobol

```cobol
                                         be a substring of the attribute value if the value
                                         includes an entity reference.
```

```

```

ATTRIBUTE-NAME                           The attribute name, the string to the left of =.

ATTRIBUTE-NATIONAL-CHARACTER             Regardless of the type of the XML document

```cobol

```cobol

```cobol
                                         specified by identifier-1 in the XML PARSE
                                         statement, XML-TEXT is empty and XML-
                                         NTEXT contains the single national character
                                         corresponding with the (numeric) character
                                         reference.
```

```

```

COMMENT                                  The text of the comment between the opening

```cobol

```cobol

```cobol
                                         character sequence "<!--" and the closing
                                         character sequence "-->".
```

```

```

CONTENT-CHARACTER                        The single character corresponding with the

```cobol

```cobol

```cobol
                                         predefined entity reference in the element content.
```

```

```

CONTENT-CHARACTERS                       The element content between start and end tags.

```cobol

```cobol

```cobol
                                         This can be a sub-string of the element content if
                                         the content contains an entity reference or another
                                         element.
```

```

```

Table 38. Contents of XML-EVENT and XML-TEXT or XML-NTEXT special registers (continued)

XML event (content of XML-EVENT)  Content of XML-TEXT or XML-NTEXT

CONTENT-NATIONAL-CHARACTER        Regardless of the type of the XML document

```cobol

```cobol

```cobol
                                  specified by identifier-1 in the XML PARSE
                                  statement, XML-TEXT is empty and XML-
                                  NTEXT contains the single national character
                                  corresponding with the (numeric) character
                                  reference.
```

```

```

DOCUMENT-TYPE-DECLARATION         The entire document type declaration including

```cobol

```cobol

```cobol
                                  the opening and closing character sequences, "<!
                                  DOCTYPE" and ">".
```

```

```

ENCODING-DECLARATION              The value, between quotes or apostrophes, of the

```cobol

```cobol

```cobol
                                  encoding declaration in the XML declaration.
```

```

```

END-OF-CDATA-SECTION              Always contains the string "]]>".

END-OF-DOCUMENT                   Null, zero-length.

END-OF-ELEMENT                    The name of the end element tag or empty element

```cobol

```cobol

```cobol
                                  tag.
```

```

```

EXCEPTION                         The part of the document successfully scanned, up


```cobol

```cobol

```cobol
                                  to and including the point at which the exception
                                  was detected. 1
```

```

```

PROCESSING-INSTRUCTION-DATA       The rest of the processing instruction, not including

```cobol

```cobol

```cobol
                                  the closing sequence, "?>", but including trailing,
                                  and not leading, white space characters.
```

```

```

PROCESSING-INSTRUCTION-TARGET     The processing instruction target name, which

```cobol

```cobol

```cobol
                                  occurs immediately after the processing instruction
                                  opening sequence, "<?".
```

```

```

STANDALONE-DECLARATION            The value, between quotes or apostrophes, of the

```cobol

```cobol

```cobol
                                  standalone declaration in the XML declaration.
```

```

```

START-OF-CDATA-SECTION            Always contains the string "<![CDATA[".

START-OF-DOCUMENT                 The entire document.

START-OF-ELEMENT                  The name of the start element tag or empty

```cobol

```cobol

```cobol
                                  element tag, also known as the element type.
```

```

```

UNKNOWN-REFERENCE-IN-CONTENT      The entity reference name, not including the "&"

```cobol

```cobol

```cobol
                                  and ";" delimiters.
```

```

```

UNKNOWN-REFERENCE-IN-ATTRIBUTE    The entity reference name, not including the "&"

```cobol

```cobol

```cobol
                                  and ";" delimiters.
```

```

```

VERSION-INFORMATION               The value, between quotes or apostrophes, of the

```cobol

```cobol

```cobol
                                  version declaration in the XML declaration. This is
                                  currently always "1.0".
```

```

```

Note:

1. Exceptions for encoding conflicts are signaled before parsing begins. For these exceptions, XML-TEXT

```cobol

```cobol

```cobol
    is either zero-length or contains just the encoding declaration value from the document. See the ILE
    COBOL Programmer's Guide for information on XML exception codes.

                                                        Procedure Division 483
       XML-NTEXT Special Register

         The XML-NTEXT special register is defined during XML parsing to contain document fragments that are
         USAGE NATIONAL.

         XML-NTEXT is an elementary national data item of the length of the contained XML document fragment.
         The length of XML-NTEXT can vary from zero through 8,000,000 national character positions. The
         maximum byte length is 16,000,000.

         Note: There is no equivalent COBOL data description entry.

         When used in nested programs, this special register is implicitly defined with the global attribute in the
         outermost program.

         The parser sets XML-NTEXT to the document fragment associated with an event before transferring
         control to the processing procedure, in these cases:

          When the operand of the XML PARSE statement is a national data item
          For the ATTRIBUTE-NATIONAL-CHARACTER event, and
          For the CONTENT-NATIONAL-CHARACTER event.

         When XML-NTEXT is set, the XML-TEXT special register has a length of zero. At any given time, only one
         of the two special registers XML-NTEXT and XML-TEXT has a non-zero length.

         Use the LENGTH function to determine the number of national characters that XML-NTEXT contains. The
         LENGTH OF special register for XML-NTEXT has the number of bytes, rather than the number of national
         characters, contained in XML-NTEXT.

         Note: The START-DOCUMENT event may be greater than 8,000,000 national characters. In this case,
         special register XML-NTEXT will contain only the first 8,000,000 characters of the event, and its LENGTH
         will be set to 16,000,000 bytes.

         XML-NTEXT cannot be used as a receiving item.

       XML-TEXT Special Register

         The XML-TEXT special register is defined during XML parsing to contain document fragments that are of
         class alphanumeric.

         XML-TEXT is an elementary alphanumeric data item of the length of the contained XML document
         fragment. The length of XML-TEXT can vary from zero through 16,000,000 bytes.

         Note: There is no equivalent COBOL data description entry.

         When used in nested programs, this special register is implicitly defined with the global attribute in the
         outermost program.

         The parser sets XML-TEXT to the document fragment associated with an event before transferring
         control to the processing procedure when the operand of the XML PARSE statement is an alphanumeric
         data item, except for the ATTRIBUTE-NATIONAL-CHARACTER event and the CONTENT-NATIONAL-
         CHARACTER event.

         When XML-TEXT is set, the XML-NTEXT special register has a length of zero. At any given time, only one
         of the two special registers XML-NTEXT and XML-TEXT has a non-zero length.

         Use the LENGTH function or the LENGTH OF special register for XML-TEXT to determine the number of
         bytes that XML-TEXT contains.

         Note: The START-DOCUMENT event may be greater than 16,000,000 characters. In this case, special
         register XML-TEXT will contain only the first 16,000,000 characters of the event, and its LENGTH will be
         set to 16,000,000 bytes.

         XML-TEXT cannot be used as a receiving item.
```

```

```

> **End of IBM Extension**
```cobol

```cobol

```cobol
         The evaluation of any intrinsic function is not affected by the context in which it appears; in other words,
         function evaluation is not affected by operations or operands outside the function. However, evaluation of
         a function can be affected by the attributes of its arguments.
```

```

```

Specifying a Function


```cobol

```cobol

```cobol
         The general format of a function-identifier is:

         Format

                FUNCTION function-name-1
```

```

```

(  argument-1  )


```cobol

```cobol

```cobol
                     reference-modifier
```

```

```

function-name-1

```cobol

```cobol

```cobol
     Function-name-1 must be one of the Intrinsic Function names.
```

```

```

argument-1

```cobol

```cobol

```cobol
     Argument-1 must be an identifier, literal (other than a figurative constant), or arithmetic expression.
```

```

```

reference-modifier

```cobol

```cobol

```cobol
     Can be specified only for functions of the category alphanumeric or DBCS.
```

```

```

The following examples show an intrinsic function invocation for an alphanumeric source statement and a
numeric source statement.


```cobol

```cobol

```cobol
                                                                                                               Procedure Division 485
         The alphanumeric source statement:

             MOVE FUNCTION UPPER-CASE("hello") TO DATA-NAME.

         replaces each lowercase letter in the argument with the corresponding uppercase letter, resulting in the
         movement of HELLO into DATA-NAME.
         The numeric source statement,

             COMPUTE NUM-ITEM = FUNCTION MEAN(A B C)

         Adds the values of A, B, and C then divides by 3, and places the result in NUM-ITEM.
         Within a Procedure Division statement, each function-identifier is evaluated at the same time as any
         reference modification or subscripting associated with an identifier in that same position would be
         evaluated.
```

```

```

Types of Functions


```cobol

```cobol

```cobol
         There are seven types of functions:
          Alphanumeric
          Numeric
```

```

```

> **IBM Extension**

```cobol

```cobol

```cobol
          DBCS
          National
          Date-Time
          Boolean
```

```

```

> **End of IBM Extension**
```cobol

```cobol

```cobol
         Integer functions are of the class and category numeric. The returned value is always considered to
         have an operational sign and is an integer intermediate result. The number of digit positions in the

         value returned is determined by the function definition. For more information, see the IBM Rational
         Development Studio for i: ILE COBOL Programmer's Guide.
```

```

```

Rules for Usage


```cobol

```cobol

```cobol
         Alphanumeric Functions
              An alphanumeric function can be specified wherever an identifier is permitted in the general formats,
              and where the rules associated with the general formats do not specifically prohibit reference to
              functions. However it cannot be specified:

               As a receiving operand of any statement
               Where the rules associated with the general formats require the data item being referenced to have

                particular characteristics (such as class and category, usage, size, and permissible values) and the
                evaluation of the function according to its definition and the particular arguments specified does not
                have these characteristics.

              A reference modification for an alphanumeric function is allowed. If reference modification is
              specified for a function, the evaluation of the reference modification takes place immediately after
              the evaluation of the function.

              An alphanumeric function can be referenced as an argument for a function which allows an
              alphanumeric argument.

         Numeric Functions
              A numeric function can be used only where an arithmetic expression can be specified.

              A numeric function can be referenced as an argument for a function that allows a numeric argument.

              A numeric function cannot be used where an integer operand is required, even if the particular
              reference will yield an integer value. The INTEGER or INTEGER-PART functions can be used to force
              the type of a numeric argument to be an integer.
```

```

```

> **IBM Extension**

```cobol

```cobol

```cobol
         DBCS Functions
              A DBCS function can be specified wherever a DBCS identifier is permitted in the general formats,
              and wherever the rules associated with the general formats do not specifically prohibit reference to
              functions. However, it cannot be specified:

               As a receiving operand of any statement.
               Where the rules associated with the general formats require the data item being referenced to have

                particular characteristics (such as class and category, usage, size, and permissible values), and the
                evaluation of the function according to its definition and the particular arguments specified does not
                have these characteristics.

              A reference modification for a DBCS function is allowed. If reference modification is specified for a
              function, the evaluation of the reference modification takes place immediately after the evaluation of
              the function.

              A DBCS function can be referenced as an argument for a function that allows a DBCS argument.

         National Functions
              A national function can be specified wherever a national identifier is permitted in the general formats,
              and wherever the rules associated with the general formats do not specifically prohibit reference to
              functions. However, it cannot be specified:

               As a receiving operand of any statement.
               Where the rules associated with the general formats require the data item being referenced to have

                particular characteristics (such as class and category, usage, size, and permissible values), and the
                evaluation of the function according to its definition and the particular arguments specified does not
                have these characteristics.

              A national function can be referenced as an argument for a function that allows a national argument.

                                                                                                                        Procedure Division 487
         Date-Time Functions
              A date-time function can be specified wherever a date-time identifier is permitted in the general
              formats, and wherever the rules associated with the general formats do not specifically prohibit
              reference to functions. However, it cannot be specified:

               As a receiving operand of any statement.
               Where the rules associated with the general formats require the data item being referenced to have

                particular characteristics (such as class and category, usage, size, and permissible values), and the
                evaluation of the function according to its definition and the particular arguments specified would
                not have these characteristics.

              A date-time function is allowed as part of a relation condition. If a date-time function is specified
              in a relation condition, the evaluation of the relation condition takes place immediately after the
              evaluation of the function.

              A date-time function can be referenced as an argument for a function that allows a date-time
              argument.

         Boolean Functions
              A boolean function can be specified wherever a boolean identifier is permitted in the general formats,
              and wherever the rules associated with the general formats do not specifically prohibit reference to
              functions. However, it cannot be specified:

               As a receiving operand of any statement.
               Where the rules associated with the general formats require the data item being referenced to have

                particular characteristics (such as class and category, usage, size, and permissible values), and the
                evaluation of the function according to its definition and the particular arguments specified would
                not have these characteristics.

              A boolean function is allowed as part of a relation condition. If a boolean function is specified
              in a relation condition, the evaluation of the relation condition takes place immediately after the
              evaluation of the function.

              A boolean function can be referenced as an argument for a function that allows a boolean argument.
```

```

```

> **End of IBM Extension**
Index

```cobol

```cobol

```cobol
     An index data item. The size associated with the argument may be used in determining the value of
     the argument.
```

```

```

Integer

```cobol

```cobol

```cobol
     An arithmetic expression that always results in an integer value. The value of this expression,
     including its sign, is used to determine the value of the function.
```

```

```

Numeric

```cobol

```cobol

```cobol
     An arithmetic expression, whose value, including its sign, is used to determine the value of the
     function.
```

```

```

> **IBM Extension**
Keyword

```cobol

```cobol

```cobol
     A keyword should be specified in accordance with the function definition.
```

```

```

Mnemonic-Name

```cobol

```cobol

```cobol
     A mnemonic-name defined in the SPECIAL-NAMES paragraph shall be specified. The feature
     associated with the mnemonic-name may be used in determining the value of the function.
```

```

```

Pointer

```cobol

```cobol

```cobol
     A pointer identifier. The size associated with the argument may be used in determining the value of
     the function.
```

```

```

Type Declaration

```cobol

```cobol

```cobol
     A type-name shall be specified. The size associated with the type declaration may be used in
     determining the value of the function.

                                                                                                               Procedure Division 489
         Special-Register
              A special-register should be specified in accordance with the function definition. The information
              associated with the special-register may be used in determining the value of the function.
```

```

```

> **End of IBM Extension**
```cobol

```cobol

```cobol
      Order of Precedence for the Evaluation of Function Arguments

         When a function is evaluated, its arguments are evaluated individually in the order specified in the list of
         arguments, from left to right. The argument being evaluated can be a function-identifier, or it can be an
         expression containing function-identifiers.
         If an arithmetic expression is specified as an argument, and if the first operator in the expression is a
         unary plus or a unary minus, it must be immediately preceded by a left parenthesis. For example, function
         MEAN(x-y z) would be the mean of two arguments: x-y and z.
         To get the mean of the unary minus of y, the parentheses would be added as follows:

             MEAN((x) (-y) z)

         Note: As in the preceding example, when you are taking the mean of unary minus and the unary minus
         is not the first of multiple arguments, you also need to enclose the preceding arguments in brackets. This
         ensures that the unary minus, (-y) in this example, will not be interpreted as a subscript.
```

```

```

ALL Subscripting


```cobol

```cobol

```cobol
         When a function allows an argument to be repeated a variable number of times, you can refer to a table by
         specifying the data-name and any qualifiers that identify the table. This can be followed immediately by
         subscripting where one or more of the subscripts is the word ALL.
         Note: The evaluation of an ALL subscript must result in at least one argument or the value returned by the
         function will be undefined; however, the situation can be diagnosed at run time by specifying the *RANGE
         compiler option.
```

```

```

Specifying ALL as a subscript is equivalent to specifying all table elements possible using every valid
subscript in that subscript position.

For a table argument specified as "Table-name(ALL)", the order of the implicit specification of each table
element as an argument is from left to right, where the first (or leftmost) argument is "Table-name(1)"
and ALL has been replaced by 1. The next argument is "Table-name(2)", where the subscript has been
incremented by 1. This process continues, with the subscript being incremented by 1 to produce an
implicit argument, until the ALL subscript has been incremented through its range of values.

For example,

  FUNCTION MEAN(Table(ALL))

is equivalent to

  FUNCTION MEAN(Table(1) Table(2) Table(3)... Table(n))

where n is the number of elements in Table.

If there are multiple ALL subscripts, "Table-name(ALL, ALL, ALL)", the first implicit argument is "Table-
name(1, 1, 1)", where each ALL has been replaced by 1. The next argument is "Table-name(1, 1, 2)",
where the rightmost subscript has been incremented by 1. The subscript represented by the rightmost
ALL is incremented through its range of values to produce an implicit argument for each value.

Once a subscript specified as ALL has been incremented through its range of values, the next subscript
to the left that is specified as ALL is incremented by 1. Each subscript specified as ALL to the right of
the newly incremented subscript is set to 1 to produce an implicit argument. Once again, the subscript
represented by the rightmost ALL is incremented through its range of values to produce an implicit
argument for each value. This process is repeated until each subscript specified as ALL has been
incremented through its range of values.

For example,

  FUNCTION MEAN(Table(ALL, ALL))

is equivalent to

  FUNCTION MEAN(Table(1, 1) Table(1, 2) Table(1, 3)... Table(1, n)

```cobol

```cobol

```cobol
                           Table(2, 1) Table(2, 2) Table(2, 3)... Table(2, n)
                           Table(3, 1) Table(3, 2) Table(3, 3)... Table(3, n)
                                                                 .
                                                                 .
                                                                 .
                           Table(m, 1) Table(m, 2) Table(m, 3)... Table(m, n))
```

```

```

where n is the number of elements in the column dimension of Table, and m is the number of elements in
the row dimension of Table.

ALL subscripts can be combined with literal, data-name, or index-name subscripts to reference
multidimensional tables.

For example,

  FUNCTION MEAN(Table(ALL, 2))

is equivalent to

  FUNCTION MEAN(Table(1, 2)

```cobol

```cobol

```cobol
                           Table(2, 2)
                           Table(3, 2)
                                   .
                                   .
                                   .
                           Table(m, 2))
```

```

```

where m is the number of elements in the row dimension of Table.


```cobol

```cobol

```cobol
                                                                                                               Procedure Division 491
         If an ALL subscript is specified for an argument and the argument is reference modified, then the
         reference-modifier is applied to each of the implicitly specified elements of the table.
         If an ALL subscript is specified for an operand that is reference-modified, the reference-modifier is
         applied to each of the implicitly specified elements of the table.
         If the ALL subscript is associated with an OCCURS DEPENDING ON clause, the range of values is
         determined by the object of the OCCURS DEPENDING ON clause.
         For example, given a payroll record definition such as:

             01 PAYROLL.
                 02 PAYROLL-WEEK PIC 99.
                 02 PAYROLL-HOURS PIC 999 OCCURS 1 TO 52
                      DEPENDING ON PAYROLL-WEEK.

         The following COMPUTE statement could be used to identify the mean hours worked in any week:
         The following COMPUTE statements could be used to identify total year-to-date hours, the maximum
         hours worked in any week, and the specific week corresponding to the maximum hours:

                      COMPUTE YTD-HOURS = FUNCTION SUM (PAYROLL-HOURS(ALL))
                      COMPUTE MAX-HOURS = FUNCTION MAX (PAYROLL-HOURS(ALL))
                      COMPUTE MAX-WEEK = FUNCTION ORD-MAX (PAYROLL-DAYS(ALL))

         In this function invocation the subscript ALL is used to reference all elements of the PAYROLL-HOURS
         array (depending on the execution time value of the PAYROLL-WEEK field).
```

```

```

Function Definitions


```cobol

```cobol

```cobol
         Table 39 on page 493 provides an overview of the argument type, function type and value returned for
         each of the intrinsic functions. Argument types and function types are abbreviated as follows:
          A = alphabetic
```

```

```

> **IBM Extension**

```cobol

```cobol

```cobol
          B = boolean
          D = DBCS
          DA = date-time
```

```

```

> **End of IBM Extension**
```cobol

```cobol

```cobol
          N = numeric
          NL = national
```

```

```

> **IBM Extension**

```cobol

```cobol

```cobol
          P = pointer
          S = special-register
          T = type-name
```

```

```

> **End of IBM Extension**
ANNUITY

The ANNUITY function returns a numeric value that approximates the ratio of an annuity paid at the
end of each period, for a given number of periods, at a given interest rate, to an initial value of one.
The number of periods is specified by argument-2; the rate of interest is specified by argument-1. For
example, if argument-1 is zero and argument-2 is four, the value returned is the approximation of the ratio
1 / 4.

The function type is numeric.

Format

FUNCTION ANNUITY  ( argument-1 argument-2  )

argument-1

```cobol

```cobol

```cobol
     Must be class numeric. The value of argument-1 must be greater than or equal to zero.
```

```

```

argument-2

```cobol

```cobol

```cobol
     Must be a positive integer.
```

```

```

When the value of argument-1 is zero, the value returned by the function is the approximation of:

  1 / ARGUMENT-2

When the value of argument-1 is not zero, the value of the function is the approximation of:

  ARGUMENT-1 / (1 - (1 + ARGUMENT-1) ** (- ARGUMENT-2))

ASIN


```cobol

```cobol

```cobol
         The ASIN function returns a numeric value in radians that approximates the arcsine of the argument
         specified.
         The function type is numeric.
         Format

                FUNCTION ASIN ( argument-1 )

         argument-1
              Must be class numeric. The value of argument-1 must be greater than or equal to -1 and less than or
              equal to +1.

         The returned value is the approximation of the arcsine of argument-1, and is greater than or equal to -Pi/2
         and less than or equal to +Pi/2.
```

```

```

ATAN


```cobol

```cobol

```cobol
         The ATAN function returns a numeric value in radians that approximates the arctangent of the argument
         specified.
         The function type is numeric.
         Format

                FUNCTION ATAN ( argument-1 )

         argument-1
              Must be class numeric.

         The returned value is the approximation of the arctangent of argument-1, and is greater than -Pi/2 and
         less than +Pi/2.
```

```

```

CHAR


```cobol

```cobol

```cobol
         The CHAR function returns a one-character alphanumeric value that is a character in the program
         collating sequence having the ordinal position equal to the value of the argument specified.
         The function type is alphanumeric.
         Format

                FUNCTION CHAR (argument-1)
```

```

```

argument-1

```cobol

```cobol

```cobol
     Must be an integer. The value must be greater than zero and less than or equal to the number of
     positions in the collating sequence.
```

```

```

If more than one character has the same position in the program collating sequence, the character
returned as the function value is that of the first literal specified for that character position in the
ALPHABET clause.

If the current program collating sequence was not specified by an ALPHABET clause, the EBCDIC collating
sequence is used.
> **IBM Extension**
CONVERT-DATE-TIME

The CONVERT-DATE-TIME function takes an item of class alphanumeric, numeric, or date-time and
returns a date-time item.

The function type is date-time.

The length of the returned value depends on the length allowed for the format of the date, time, or
timestamp item specified in argument-2 through argument-4.

Format

FUNCTION CONVERT-DATE-TIME       ( argument-1 argument-2


```cobol

```cobol

```cobol
                                                                            )
              argument-3

                                          argument-4
```

```

```

argument-1

```cobol

```cobol

```cobol
     Can be:

                                                                               Procedure Division 499
               A date, time, or timestamp item
               An item of class alphanumeric
               A non-numeric literal
               An item of class numeric integer.

         argument-2
              Specifies the category of the return value and must be one of the following keywords:

               DATE
               TIME
               TIMESTAMP.

              If argument-1 is a date, time, or timestamp item, CONVERT-DATE-TIME can only convert:

               A date to a date, or a timestamp
               A time to a time, or a timestamp
               A timestamp to a date, a time, or a timestamp.

              If argument-2 is TIMESTAMP, argument-3 can only be specified with FORMAT OF special register, and
              argument-4 cannot be specified.

              If argument-1 is a date-time item, a date-time move is done.

              If argument-1 is a numeric integer, the returned date-time item will be right-justified and truncated, if
              it is longer than what is allowed by the date-time format specified in argument-3.

              If argument-1 is anything else, the returned date-time item will be left-justified and truncated, if it is
              longer than what is allowed by the date-time format specified in argument-3.

         argument-3
              Specifies the format of a date or time item. It must be:

               A nonnumeric literal at least 2 characters long
               The keyword LOCALE
               The FORMAT OF special register.

              For a list of valid literals and the rules that this argument must follow, refer to the SPECIAL-NAMES
              FORMAT clause described in "FORMAT Clause" on page 93.

              Argument-3 should represent a category that is referred to by argument-2.

              If argument-3 is the keyword LOCALE, then the format of the date or time is based on a LOCALE.
              If argument-4 is not specified, the current locale is used, otherwise the locale associated with the
              mnemonic-name or the LOCALE OF special register is used.

              If argument-3 is not specified, the format of the returned value is dependent on the SPECIAL-
              NAMES FORMAT clause. If no format has been defined in the SPECIAL-NAMES paragraph, *ISO
              format is used. For TIMESTAMP, if argument-3 is not specified, the default format of @Y-%m-%d-
              %H.%M.%S.@Sm is used.

         argument-4
              Must be a mnemonic-name associated with a LOCALE, or the LOCALE OF special register.

              Argument-4 must follow these rules:

               If argument-4 is specified and argument-3 is a locale-based format literal, for example contains %p,
                then the locale-based format literal would use the locale specified in argument-4 to determine the
                actual value of the conversion specifiers.

               If argument-3 is a locale-based format literal (for example, contains %p) and argument-4 is not
                specified, the locale-based format literal would use the current locale to determine the actual value
                of the conversion specifiers.
```

```

```

 If argument-3 is a locale-based format literal (for example, contains %p), and the LOCALE OF
  special register is used to refer to a non-locale item, the locale-based format literal would use the
  default locale to determine the actual value of the conversion specifiers.

Examples

The following examples show how the CONVERT-DATE-TIME intrinsic function can be used:

MOVE  FUNCTION CONVERT-DATE-TIME ('95/05/30'  DATE)
MOVE  TO date-1.
MOVE  FUNCTION CONVERT-DATE-TIME
MOVE  ('95/05/30' DATE '%y/%m/%d')

```cobol

```cobol

```cobol
      TO date-1.
      FUNCTION CONVERT-DATE-TIME
      ('95/05/30' DATE '%y/%m/%d' my-locale)
      TO date-1.
      FUNCTION CONVERT-DATE-TIME
      ('95/05/30' DATE LOCALE my-locale)
      TO date-1.
```

```

```

> **End of IBM Extension**
```cobol

```cobol

```cobol
                                                                   Procedure Division 503
```

```

```

> **IBM Extension**
DAY-TO-YYYYDDD

The DAY-TO-YYYYDDD function converts argument-1 from the form YYnnn to the form YYYYnnn.
Argument-2, when added to the year at the time of execution, defines the ending year of a 100-year
interval, or sliding window, into which the year of argument-1 falls.

The type of the function is integer.

Format

FUNCTION DAY-TO-YYYYDDD  ( argument-1                             )


```cobol

```cobol

```cobol
                                           argument-2
```

```

```

argument-1

```cobol

```cobol

```cobol
     Must be a positive integer less than 100000.
```

```

```

argument-2

```cobol

```cobol

```cobol
     Must be an integer. If argument-2 is omitted, the function will be evaluated with a value of 50 for
     argument-2. At the time of execution, the sum of the year with argument-2 will be less than 10000,
     and greater than 1699.
```

```

```

The equivalent arithmetic expression is:

  (FUNCTION YEAR-TO-YYYY (YY, argument-2) * 1000 + nnn)

where

  YY = (argument-1/1000) truncated to an integer value
  nnn = argument-1 modulus 1000

This function supports a sliding window algorithm. See "YEAR-TO-YYYY" on page 532 for a discussion of
how to specify a fixed window.

Examples

In the year 1996, the returned value for:

FUNCTION DAY-TO-YYYYDDD(85003, 10)

is 1985003.
In the year 2013, the returned value for:

FUNCTION DAY-TO-YYYYDDD(95005,(-10))

is 1995005.
> **End of IBM Extension**
If argument-2 is omitted, the target code page is the one in effect for the CCSID compiler option when the
source code was compiled. If the target code page in effect is 65535, then default CCSID 37 will be used.

The returned value is an alphanumeric character string consisting of the characters of argument-1
converted to the target code page representation. When a source character cannot be converted to a
character in the target code page, the source character is replaced with the system-defined substitution
character X'3F' for a single-byte EBCDIC target code page and X'FEFE' for a DBCS code page. No
exception condition is raised.

The length of the returned value depends on the content of argument-1 and the characteristics of the
target code page.

Exceptions: If the conversion fails, a severe run-time error occurs. Verify that the conversion from the
national data (coded using the UCS-2 CCSID specified in the National CCSID compiler option or in the
NTLCCSID PROCESS option) to the target CCSID is supported on the operating system.

Usage notes

1. If the target code page is a mixed SBCS/DBCS EBCDIC code page, the returned value can include DBCS
   substrings delimited by shift-out and shift-in control characters.

2. The DISPLAY-OF function, with an integer argument-2 specified, can be used to generate character
   data represented in a code page that differs from that specified in the CCSID compiler option. Special
   care needs to be taken because subsequent COBOL operations on that data can involve implicit
   conversions that assume the data is represented in the EBCDIC code page specified in the CCSID
   compiler option.

Format 2: Specify user substitution character

FUNCTION DISPLAY-OF  ( argument-1 argument-3 )

argument-1

```cobol

```cobol

```cobol
     Must be of class national. Argument-1 identifies the source string for the conversion.
```

```

```

argument-3

```cobol

```cobol

```cobol
     Must be a literal or data item of class alphabetic, alphanumeric or DBCS, with one character position
     in length. Argument-3 specifies an alphanumeric or DBCS substitution character used in conversion
     of national characters for which there is no corresponding alphanumeric or DBCS character. User
     substitution character is only supported for EBCDIC and ASCII code pages. If it is used for another
     code page such as EUC, a compiler error message (of severity 30) will be issued and argument-3 will
     be ignored.

     User substitution character has the same CCSID as the target code page CCSID in effect. If the
     target code page CCSID in effect is double byte, only double byte substitution character (DBCS) can
     be specified as argument-3. If the target code page CCSID in effect is single byte or mixed byte,
     only single byte substitution character (alphabetic or alphanumeric) can be specified as argument-3,
     double byte substitution character for mixed byte CCSID can not be replaced by user substitution
     character. If inconsistency between the target CCSID type and argument-3 class is detected at
     compile time, a compiler error message (of severity 30) will be issued; if inconsistency is detected at
     runtime, a severe run-time message will be issued. If user answers the message with 'G' to continue
     the program, argument-3 will be ignored.
```

```

```

The target code page is the one in effect for the CCSID compiler option when the source code was
compiled. If the CCSID compiler option in effect is 65535, then default CCSID 37 will be used.

The returned value is an alphanumeric character string consisting of the characters of argument-1
converted to the target code page representation. When a source character cannot be converted to a


```cobol

```cobol

```cobol
                                                Procedure Division 505
```

```

```

character in the target code page, the source character is replaced with the user substitution character
argument-3. No exception condition is raised.

The length of the returned value depends on the content of argument-1 and the characteristics of the
target code page.

Exceptions: If the conversion fails, a severe run-time error occurs. Verify that the conversion from the
source ccsid (UCS-2) to the target CCSID is supported on the operating system.

You can nest the DISPLAY-OF and NATIONAL-OF intrinsic functions to easily convert from any CCSID to
any other CCSID.

For example, the following code converts an EBCDIC string to an ASCII string:


```cobol

```cobol

```cobol
     77 EBCDIC-CCSID PIC 9(4) BINARY VALUE 1140.
     77 ASCII-CCSID PIC 9(4) BINARY VALUE 819.
     77 Input-EBCDIC PIC X(80).
     77 ASCII-Output PIC X(80).
     . . .
```

```

```

  * Convert EBCDIC to ASCII


```cobol

```cobol

```cobol
             Move Function
                Display-of
                    (Function National-of
                         (Input-EBCDIC EBCDIC-CCSID)
                        ASCII-CCSID
                    )

             to ASCII-output
```

```

```

> **IBM Extension**
EXTRACT-DATE-TIME

The EXTRACT-DATE-TIME function returns part of a date, time, or timestamp item.

The function type is integer or alphanumeric. If argument-2 is a keyword (such as MONTHS or DAYS),
or consists of only numeric specifiers, an integer is returned. Otherwise, an alphanumeric data item is
returned.

The length of the result depends on the values extracted from the date-time item.

Format

FUNCTION EXTRACT-DATE-TIME  ( argument-1 argument-2 )

argument-1

```cobol

```cobol

```cobol
     Must be a date, time, or timestamp item.
```

```

```

argument-2

```cobol

```cobol

```cobol
     Specifies the values to be returned by the EXTRACT-DATE-TIME function.

     Argument-2 is a keyword that represents a duration or a non-numeric literal that contains one or more
     separators and conversion specifications.

     If the non-numeric literal contains only numeric conversion specifiers, the value returned by
     the EXTRACT-DATE-TIME function is an integer. A non-numeric literal containing separators or
     alphanumeric conversion specifiers will result in an alphanumeric return value.

     If argument-2 is a keyword, an integer is returned.

     The valid durations and their equivalent conversion specifications are:

      YEARS ('@Y')
      MONTHS ('%m')
      DAYS ('%d')
      HOURS ('%H')
      MINUTES ('%M')
      SECONDS ('%S')
```

```

```

 MICROSECONDS ('@Sm').

 PICOSECONDS ('@Sp').

For a list of other valid conversion specifications see Table 5 on page 94 in the description of the
FORMAT clause of the SPECIAL-NAMES paragraph.

The duration keyword or conversion specifier used must be consistent with argument-1. For example,
the duration keywords must obey the following rules:

1. YEARS, MONTHS, and DAYS can only be extracted from a date or timestamp item.

2. HOURS, MINUTES, SECONDS, and MICROSECONDS can only be extracted from a time or

```cobol

```cobol

```cobol
    timestamp item.
```

```

```

3. If argument-1 is a locale-based data item, and argument-2 contains locale-based conversion

```cobol

```cobol

```cobol
    specifiers (such as %p), the locale-based conversion specifier (%p, in this case) uses the locale of
    argument-1.

    If argument-1 is not a locale-based data item, then the locale-based conversion specifier (%p,
    in this case) is treated as a non-locale-based conversion specifier and the % is replaced with an
    @. Using our example, this means that %p would become @p, where @p is the non-locale-based
    equivalent of %p.
```

```

```

4. PICOSECONDS can only be extracted from a timestamp item.

Examples

The following examples show how the EXTRACT-DATE-TIME intrinsic function can be used:


```cobol

```cobol

```cobol
         COMPUTE integer-1 = FUNCTION EXTRACT-DATE-TIME (date-3 MONTHS).
         COMPUTE integer-1 = FUNCTION EXTRACT-DATE-TIME (date-3 '%m').
         MOVE FUNCTION EXTRACT-DATE-TIME (date-2 '%m/%d') to alphanum-1.
```

```

```

> **End of IBM Extension**
INTEGER


```cobol

```cobol

```cobol
         The INTEGER function returns the greatest integer value that is less than or equal to the argument.
         The function type is integer.
         Format

                FUNCTION INTEGER ( argument-1 )
```

```

```

argument-1

```cobol

```cobol

```cobol
     Must be class numeric.
```

```

```

The returned value is the greatest integer less than or equal to the value of argument-1. For example,

  FUNCTION INTEGER (2.5)

will return a value of 2; and

  FUNCTION INTEGER (-2.5)

will return a value of -3.

INTEGER-OF-DATE

The INTEGER-OF-DATE function converts a date in the Gregorian calendar from standard date form
(YYYYMMDD) to integer date form.

The function type is integer.

The function result is a seven-digit integer with a range from 1 to 3,067,671.

Format

FUNCTION INTEGER-OF-DATE       ( argument-1 )

argument-1

```cobol

```cobol

```cobol
     Must be an integer of the form YYYYMMDD, whose value is obtained from the calculation (YYYY *
     10,000) + (MM * 100) + DD.

      YYYY represents the year in the Gregorian calendar. It must be an integer greater than 1600, but not
       greater than 9999.

      MM represents a month and must be a positive integer less than 13.

      DD represents a day and must be a positive integer less than 32, provided that it is valid for the
       specified month and year combination.
```

```

```

The returned value is an integer that is the number of days the date represented by argument-1 succeeds
December 31, 1600 in the Gregorian calendar.

INTEGER-OF-DAY

The INTEGER-OF-DAY function converts a date in the Gregorian calendar from Julian date form
(YYYYDDD) to integer date form.

The function type is integer.

The function result is a seven-digit integer.

Format

FUNCTION INTEGER-OF-DAY        ( argument-1 )

argument-1

```cobol

```cobol

```cobol
     Must be an integer of the form YYYYDDD whose value is obtained from the calculation (YYYY * 1000)
     + DDD.

      YYYY represents the year in the Gregorian calendar. It must be an integer greater than 1600, but not
       greater than 9999.

      DDD represents the day of the year. It must be a positive integer less than 367, provided that it is
       valid for the year specified.
```

```

```

The returned value is an integer that is the number of days the date represented by argument-1 succeeds
December 31, 1600 in the Gregorian calendar.


```cobol

```cobol

```cobol
                                                                                Procedure Division 509
```

```

```

INTEGER-PART

The INTEGER-PART function returns an integer that is the integer portion of the argument specified.

The function type is integer.

Format

FUNCTION INTEGER-PART          ( argument-1 )


```cobol

```cobol

```cobol
         argument-1
              Must be class numeric.

         If the value of argument-1 is zero, the returned value is zero. If the value of argument-1 is positive,
         the returned value is the greatest integer less than or equal to the value of argument-1. If the value
         of argument-1 is negative, the returned value is the least integer greater than or equal to the value of
         argument-1.
         For example,

             FUNCTION INTEGER-PART (+1.5)

         will return a value of +1; and

             FUNCTION INTEGER-PART (-1.5)

         will return a value of -1.
```

```

```

LENGTH


```cobol

```cobol

```cobol
         The LENGTH function returns an integer equal to the length of the argument in bytes. The function type is
         integer.
         The function result is a nine-digit integer.
         Format

                FUNCTION LENGTH ( argument-1 )
```

```

```

argument-1

```cobol

```cobol

```cobol
     Can be a nonnumeric, boolean, or DBCS literal; a data item of any class or category.

     If argument-1, or any data item subordinate to argument-1, is described with the DEPENDING phrase
     of the OCCURS clause, the contents of the data item referenced by the data-name specified in the
     DEPENDING phrase are used at the time the LENGTH function is evaluated.

     Argument-1 can be a type-name, or an item that is subordinate to a type-name.
```

```

```

A data item described with USAGE IS POINTER or USAGE IS PROCEDURE-POINTER can be used as
argument-1 to the LENGTH function. The result will always be 16.

The ADDRESS OF special register, or the LENGTH OF special register, can be used as argument-1 to the
LENGTH function. The result will always be 16 or 4 respectively, independent of the ADDRESS OF or
LENGTH OF object.

If argument-1 is a nonnumeric literal, an elementary data item, or a group data item that does not contain
a variable occurrence data item, the value returned is an integer equal to the length of argument-1 in
character positions.

If argument-1 is a null-terminated nonnumeric literal, the returned value is equal to the number of
alphanumeric character positions in the literal excluding the null character at the end of the literal. The
length of a null-terminated nonnumeric literal containing a mix of single-byte and double-byte characters
is counted as though each byte were a single-byte character.
> **IBM Extension**
If argument-1 is a DBCS or national data item or literal, the returned value is the length of the argument in
DBCS or national character positions. For example, FUNCTION LENGTH (G"D1D2") will return the value
2, not 4.
> **End of IBM Extension**
> **IBM Extension**
LOCALE-TIME


```cobol

```cobol

```cobol
         The LOCALE-TIME function returns a character string containing a time in a culturally-appropriate format
         specified by a locale.

         The function type is alphanumeric.
```

```

```

FUNCTION LOCALE-TIME ( argument-1                   )


```cobol

```cobol

```cobol
                                   mnemonic-name-1
```

```

```

argument-1

```cobol

```cobol

```cobol
     Argument-1 must be alphanumeric or DBCS and must be 13 character positions in length.

     The content of argument-1 must be in the same format as the hours, minutes, and seconds returned
     in character positions 9 through 21 by the CURRENT-DATE function. For more information about the
     CURRENT-DATE function, refer to "CURRENT-DATE" on page 501.

                                                       Procedure Division 511
```

```

```

mnemonic-name-1

```cobol

```cobol

```cobol
     Mnemonic-name-1 must be associated with a locale in the SPECIAL-NAMES paragraph.
```

```

```

Returned Values

The following values are returned by the LOCALE-TIME intrinsic function:

1. If mnemonic-1 is specified, the locale used for formatting the time is the one associated with

```cobol

```cobol

```cobol
    mnemonic-name-1; otherwise, the current locale is used. If the locale associated with mnemonic-
    name-1 is not available, an operating system escape message is issued.
```

```

```

2. The returned value is a character-string containing the hours, minutes, and seconds of the time

```cobol

```cobol

```cobol
    specified by argument-1 in the culturally-appropriate format indicated in the locale. The value will
    be adjusted for any difference between the offset from Universal Coordinated time (Greenwich Mean
    time) held in the last five character positions of argument-1, and that specified for the LC-TOD category
    of the locale.
```

```

```

3. The length of the returned value depends on the format indicated in the locale.
> **End of IBM Extension**
The same character string as argument-1 is returned, except that each uppercase letter is replaced by the
corresponding lowercase letter. A program collating sequence or code page does not affect the returned
value.
> **IBM Extension**
If argument-1 is DBCS, the DBCS value is not affected. If argument-1 is a mixed literal, only the single
byte portions of the literal are affected.
> **End of IBM Extension**
The returned value is a national character string consisting of the characters of argument-1 converted to
national character representation (UCS-2 CCSID specified in the National CCSID compiler option or in the
NTLCCSID PROCESS option). See "Conversions and Precision" in the IBM Rational Development Studio for
i: ILE COBOL Programmer's Guide for more information.

When a source character cannot be converted to a national character, the source character is converted to
the system-defined substitution character X'FFFD'. No exception condition is raised.

The length of the returned value depends on the content of argument-1 and the characteristics of the
source code page.

Exceptions: If the conversion fails, a severe run-time error occurs. Verify that the conversion from the
source CCSID to the target CCSID (CCSID specified in the National CCSID compiler option or in the
NTLCCSID PROCESS option) is supported on the operating system.

Format 2: Specify user substitution character

FUNCTION NATIONAL-OF     ( argument-1 argument-3 )

argument-1

```cobol

```cobol

```cobol
     Must be of class alphabetic, alphanumeric, or DBCS. Argument-1 identifies the source string for the
     conversion.
```

```

```

argument-3

```cobol

```cobol

```cobol
     Must be a national literal or national data item with one character position in length.

     Argument-3 specifies a national substitution character used in conversion of alphanumeric characters
     for which there is no corresponding national character.

     The source code page is the one in effect for the CCSID compiler option when the source code was
     compiled. If the CCSID compiler option is 65535, then default CCSID 37 will be used.

     The returned value is a national character string consisting of the characters of argument-1 converted
     to national character representation (CCSID specified in the National CCSID compiler option or in the
     NTLCCSID PROCESS option). When a source character cannot be converted to a national character,
     the source character is converted to the user substitution character argument-3. No exception
     condition is raised.

     The length of the returned value depends on the content of argument-1 and the characteristics of the
     source code page.

     Exceptions: If the conversion fails, a severe run-time error occurs. Verify that the conversion from the
     source ccsid to the target CCSID (UCS-2) is supported on the operating system.
```

```

```

NUMVAL

The NUMVAL function returns the numeric value represented by the alphanumeric character string
specified in an argument. The function strips away any leading or trailing blanks in the string, producing a
numeric value that can be used in an arithmetic expression.

The function type is numeric.

Format

FUNCTION NUMVAL          ( argument-1 )

argument-1

```cobol

```cobol

```cobol
     Must be a nonnumeric literal or an alphanumeric data item whose content has the following formats:

        space         +        space           digit
                                                                 .
                      -                                                      digit

                                                                . digit

               space

                                                                                    Procedure Division 517
```

```

```

space              digit                                                   space  +

```cobol

```cobol

```cobol
                                     .
                                                 digit                            -

                                    . digit                                       CR

                                                                                  DB

          space
```

```

```

space

```cobol

```cobol

```cobol
     A string of one or more spaces.
```

```

```

digit

```cobol

```cobol

```cobol
     A string of one or more digits. The total number of digits must not exceed 18.
```

```

```

If the DECIMAL-POINT IS COMMA clause is specified in the SPECIAL-NAMES paragraph, a comma must
be used in argument-1 rather than a decimal point.

The returned value is a floating-point approximation of the numeric value represented by argument-1. See
"Conversions and Precision" in the IBM Rational Development Studio for i: ILE COBOL Programmer's Guide
for more information.

NUMVAL-C

The NUMVAL-C function returns the numeric value represented by the alphanumeric character string
specified as argument-1. Any optional currency sign specified by argument-2 and any optional commas
preceding the decimal point are stripped away, producing a numeric value that can be used in an
arithmetic expression.

The NUMVAL-C function may not be specified under the following conditions:

 More than one CURRENCY SIGN clause is specified within the program
 The WITH PICTURE SYMBOL phrase is specified in a CURRENCY SIGN clause
 A lowercase letter is specified as the currency symbol

The function type is numeric.

Format

FUNCTION NUMVAL-C     ( argument-1                                         )


```cobol

```cobol

```cobol
                                                        argument-2
```

```

```

argument-1

```cobol

```cobol

```cobol
     Must be a nonnumeric literal or an alphanumeric data item whose content has the following formats:
```

```

```

space              +           space                    cs                 space

```cobol

```cobol

```cobol
         digit
                   -

                                                        .                         space
                                                                    digit

                      , digit

                               . digit
```

```

```

space      cs         space


```cobol

```cobol

```cobol
       digit                                    .                  space
                              , digit                       digit

                                       . digit

       +       space

       -

       CR

       DB

         space
              A string of one or more spaces.

         cs
              The string of one or more characters specified by argument-2. At most, one copy of the characters
              specified by cs can occur in argument-1.

         digit
              A string of one or more digits. The total number of digits must not exceed 18.

         If the DECIMAL-POINT IS COMMA clause is specified in the SPECIAL-NAMES paragraph, the functions of
         the comma and decimal point in argument-1 are reversed.

         argument-2
              If specified, must be a nonnumeric literal or alphanumeric data item, subject to the following rules:

               It must not contain any of the digits 0 through 9, any leading or trailing spaces, or any of the + - . ,
                special characters.

               It can be of any length valid for an elementary or group data item, including zero.
               Matching of argument-2 is case-sensitive. For example, if you specify argument-2 as 'Dm', it will not

                match 'DM', 'dm' or 'dM'.

              If argument-2 is not specified, the character used for cs is the currency symbol specified for the
              program.

         The returned value is a floating-point approximation of the numeric value represented by argument-1. See
         "Conversions and Precision" in the IBM Rational Development Studio for i: ILE COBOL Programmer's Guide
         for more information.
```

```

```

ORD


```cobol

```cobol

```cobol
         The ORD function returns an integer value that is the ordinal position of its argument in the collating
         sequence for the program. The lowest ordinal position is 1.

         The function type is integer.

         Format

                FUNCTION ORD ( argument-1 )
```

```

```

argument-1

```cobol

```cobol

```cobol
     Must be one character in length and must be class alphabetic or alphanumeric.
```

```

```

The returned value is the ordinal position of argument-1 in the collating sequence for the program; it
ranges from 1 to 256 depending on the collating sequence.


```cobol

```cobol

```cobol
                                                                          Procedure Division 519
```

```

```

ORD-MAX


```cobol

```cobol

```cobol
         The ORD-MAX function returns a value that is the ordinal number position, in the argument list, of the
         argument that contains the maximum value.
         The function type is integer.
         Format
```

```

```

FUNCTION ORD-MAX  (  argument-1          )

argument-1

```cobol

```cobol

```cobol
     Must be class numeric, alphanumeric, or alphabetic (Class boolean is not allowed).
```

```

```

If more than one argument-1 is specified, all arguments must be of the same class with the exception that
the combination of alphabetic and alphanumeric arguments is allowed.

The returned value is the ordinal number that corresponds to the position of argument-1 having the
greatest value in the argument-1 series.

The comparisons used to determine the greatest valued argument-1 are made according to the rules for
simple conditions. For more information, see "Conditional Expressions" on page 233.

If more than one argument-1 has the same greatest value, the number returned corresponds to the
position of the leftmost argument-1 having that value.

ORD-MIN


```cobol

```cobol

```cobol
         The ORD-MIN function returns a value that is the ordinal number of the argument that contains the
         minimum value.
         The function type is integer.
         Format
```

```

```

FUNCTION ORD-MIN (   argument-1          )

argument-1

```cobol

```cobol

```cobol
     Must be class numeric, alphanumeric, or alphabetic (Class boolean is not allowed).
```

```

```

If more than one argument-1 is specified, all arguments must be of the same class with the exception that
the combination of alphabetic and alphanumeric arguments is allowed.

The returned value is the ordinal number that corresponds to the position of the argument-1 having the
least value in the argument-1 series.

The comparisons used to determine the least valued argument-1 are made according to the rules for
simple conditions. For more information, see "Conditional Expressions" on page 233.

If more than one argument-1 has the same least value, the number returned corresponds to the position
of the leftmost argument-1 having that value.

PARMS


```cobol

```cobol

```cobol
         The PARMS function returns the number of parameters that were passed to the program or procedure
         in which the PARMS function is used. When the PARMS function is used in a procedure that was called
         by a bound call, the value that is returned by the PARMS function is not available if the calling program
         or procedure does not pass a minimal operational descriptor. The ILE COBOL compiler always passes
         at least a minimal operational descriptor when the program is compiled for target release V7R3M0 or
         greater. ILE RPG and ILE CL programs also pass at least a minimal operational descriptor. ILE C and C++
         require the "descriptor" pragma to cause an operational descriptor to be passed. Other interfaces might

         not have any way of passing an operational descriptor. If the operational descriptor is not passed, the
         value that is returned by the PARMS function is unpredictable.
         The value that is returned by PARMS is -1 if the system determines that the operational descriptor was
         not passed, but in some cases when the system cannot detect this situation, the value that is returned by
         PARMS might be an incorrect value that is zero or greater.
         The function type is integer.
         For example, if the calling program has the following two CALL statements

             CALL PGM1 USING A B C.
             CALL PGM1 USING A B C RETURNING D.

         and the called program has the following statement

             MOVE FUNCTION PARMS TO RECEIVED-PARMS

         then the value of RECEIVED-PARMS is 3 for both calls.
         Format

                FUNCTION PARMS
```

```

```

PRESENT-VALUE


```cobol

```cobol

```cobol
         The PRESENT-VALUE function returns a value that approximates the present value of a series of future
         period-end amounts specified by argument-2 at a discount rate specified by argument-1.
         The function type is numeric.
         Format
```

```

```

FUNCTION PRESENT-VALUE  ( argument-1  argument-2  )

argument-1

```cobol

```cobol

```cobol
     Must be class numeric. Must be greater than -1.
```

```

```

argument-2

```cobol

```cobol

```cobol
     Must be class numeric.
```

```

```

The equivalent arithmetic expression for the returned value is:

1. For one occurrence of argument-2,


```cobol

```cobol

```cobol
    (argument-2 / (1 + argument-1))
```

```

```

2. For two occurrences of argument-2,


```cobol

```cobol

```cobol
    (argument-21 / (1 + argument-1) + argument-22 / (1 + argument-1)**2)
```

```

```

3. For n occurrences of argument-2,


```cobol

```cobol

```cobol
    FUNCTION SUM (argument-21 / (1 + argument-1) ... argument-2n / (1 + argument-1)**n)
```

```

```

There is one term for each occurrence of argument-2. The exponent, n, is incremented from one by one
for each term in the series.

RANDOM


```cobol

```cobol

```cobol
         The RANDOM function returns a numeric value that is a pseudo-random number from a rectangular
         distribution.

         The function type is numeric.

                                                     Procedure Division 521
     Format

          FUNCTION RANDOM

                                 ( argument-1 )

     argument-1
          If argument-1 is specified, it must be zero or a positive integer, up to and including (10**18)-1 which
          is the maximum value that can be specified in a PIC9(18) fixed item; however, only those in the
          range from zero up to and including 2,147,483,645 will yield a distinct sequence of pseudorandom
          numbers.

     If a subsequent reference specifies argument-1, a new sequence of pseudo-random numbers is started.

     If the first reference to this function in the run unit does not specify argument-1, the seed value used will
     be zero.

     In each case, subsequent references without specifying argument-1 return the next number in the current
     sequence.

     The returned value is exclusively between zero and one.

     For a given seed value, the sequence of pseudorandom numbers will always be the same.
```

```

```

RANGE


```cobol

```cobol

```cobol
         The RANGE function returns a value that is equal to the value of the maximum argument minus the value
         of the minimum argument.

         The function type depends on the argument types, as follows:

     Argument Type                                     Function Type
     All arguments integer                             Integer
     Numeric (some arguments can be integer)           Numeric

     Format

     FUNCTION RANGE (               argument-1   )

     argument-1
          Must be class numeric.

     The returned value is equal to argument-1 with the greatest value minus the argument-1 with the least
     value. The comparisons used to determine the greatest and least values are made according to the rules
     for simple conditions. For more information, see "Conditional Expressions" on page 233.

     The equivalent arithmetic expression for the RANGE function is:

       (FUNCTION MAX (argument-1) - FUNCTION MIN (argument-1))
```

```

```

REM


```cobol

```cobol

```cobol
     The REM function returns a numeric value that is the remainder of argument-1 divided by argument-2.

     The function type is numeric.

     Format

     FUNCTION REM ( argument-1 argument-2           )

     argument-1
          Must be class numeric
```

```

```

argument-2

```cobol

```cobol

```cobol
     Must be class numeric. Must not be zero.
```

```

```

The returned value is the remainder of argument-1 divided by argument-2. It is defined as the expression:

  argument-1 - (argument-2 * FUNCTION INTEGER-PART (argument-1/argument-2))

REVERSE


```cobol

```cobol

```cobol
         The REVERSE function returns a character string that is exactly the same length as the argument, whose
         characters are exactly the same as those specified in the argument, except that they are in reverse order.

         The function type depends on the argument types, as follows:
```

```

```

Argument Type          Function Type
Alphabetic             Alphanumeric
Alphanumeric           Alphanumeric
DBCS1                  DBCS1

Note: 1 IBM Extension


```cobol

```cobol

```cobol
         Format

                FUNCTION REVERSE ( argument-1 )

         argument-1
              Must be class alphabetic or alphanumeric, and must be at least one character in length.
```

```

```

> **IBM Extension**

```cobol

```cobol

```cobol
              Argument-1 can be DBCS or national.
```

```

```

> **End of IBM Extension**
```cobol

```cobol

```cobol
                                                                          Procedure Division 525
```

```

```

SUM


```cobol

```cobol

```cobol
         The SUM function returns a value that is the sum of the arguments.
         The function type depends on the argument types, as follows:
```

```

```

Argument Type                               Function Type
All arguments integer                       Integer
Numeric (some arguments can be integer)     Numeric

Format

FUNCTION SUM (  argument-1               )


```cobol

```cobol

```cobol
         argument-1
              Must be class numeric.

         The returned value is the sum of the arguments. If the argument-1 series are all integers, the value
         returned is an integer. If the argument-1 series are not all integers, a numeric value is returned.
         The equivalent arithmetic expression is:
         1. For one occurrence of argument-1,

             (argument-1)
         2. For two occurrences of argument-1,

             (argument-11 + argument-12)
         3. For n occurrences of argument-1,

             (argument-11 + argument-12 + ... + argument-1n)
```

```

```

TAN


```cobol

```cobol

```cobol
         The TAN function returns a numeric value that approximates the tangent of the angle or arc that is
         specified by the argument in radians.
         The function type is numeric.
         Format

                FUNCTION TAN ( argument-1 )

         argument-1
              Must be class numeric.

         The returned value is the approximation of the tangent of argument-1.
```

```

```

> **IBM Extension**
TEST-DATE-TIME


```cobol

```cobol

```cobol
         The TEST-DATE-TIME function takes a date, time, or timestamp item; alphanumeric item; numeric packed
         or zoned item; and determines if it is a valid date, time or timestamp. It returns true (B'1') if it is a valid
         item or false (B'0') if it is not a valid item.
         The function type is boolean.
         The length of the returned value is 1 byte.
```

```

```

Format                        ( argument-1


```cobol

```cobol

```cobol
     FUNCTION TEST-DATE-TIME

                                                                                                 )
```

```

```

argument-2


```cobol

```cobol

```cobol
                            argument-3
                                                         argument-4
```

```

```

argument-1

```cobol

```cobol

```cobol
     Can be:

      A date, time, or timestamp item
      An item of class alphanumeric
      A non-numeric literal
      An item of class numeric integer.

     If argument-1 is a date, time, or timestamp item, then argument-2 through argument-4 are optional.
     If argument-1 is not a date, time, or timestamp item, argument-2 must be specified (argument-3 and
     argument-4 are optional).

     Argument-1 is tested to see if it is a valid item, based on its type or on argument-2 through
     argument-4.
```

```

```

argument-2

```cobol

```cobol

```cobol
     Must be one of the following keywords:

      DATE
      TIME
      TIMESTAMP.

     If argument-2 is TIMESTAMP, argument-3 can only be specified with FORMAT OF special register, and
     argument-4 cannot be specified.
```

```

```

argument-3

```cobol

```cobol

```cobol
     Specifies the format of a date or time item. It must be:

      A nonnumeric literal at least 2 characters long
      The keyword LOCALE
      The FORMAT OF special register.

     For a list of valid literals see the SPECIAL-NAMES FORMAT clause.

     If argument-3 is the keyword LOCALE, then the format of the date or time is based on a LOCALE.
     If argument-4 is not specified, the current locale is used, otherwise the locale associated with the
     mnemonic-name or the LOCALE OF special register is used.

     If argument-3 is not specified, the format used for the test is the one defined in the SPECIAL-NAMES
     FORMAT clause. For TIMESTAMP, if argument-3 is not specified, the default format of @Y-%m-%d-
     %H.%M.%S.@Sm is used.
```

```

```

argument-4

```cobol

```cobol

```cobol
     Must be a mnemonic-name associated with a LOCALE, or the LOCALE OF special register.

     Argument-4 must follow these rules:

      If argument-4 is specified and argument-3 is a locale-based format literal, for example contains %p,
       then the locale-based format literal would use the locale specified in argument-4 to determine the
       actual value of the conversion specifiers.

                                                                                                    Procedure Division 527
      If argument-3 is a locale-based format literal (for example, contains %p) and argument-4 is not
       specified, the locale-based format literal would use the current locale to determine the actual value
       of the conversion specifiers.

      If argument-3 is a locale-based format literal (for example, contains %p), and the LOCALE OF
       special register is used to refer to a non-locale item, the locale-based format literal would use the
       default locale to determine the actual value of the conversion specifiers.
```

```

```

Examples

The following examples show how the TEST-DATE-TIME intrinsic function can be used:


```cobol

```cobol

```cobol
      WORKING-STORAGE SECTION.
      01 mydate1 PIC X(8) VALUE '07312013'.

      PROCEDURE DIVISION.

      IF FUNCTION TEST-DATE-TIME (mydate1 DATE '%d%m%Y') = B'1'
           DISPLAY 'Valid Date'

      END-IF.
```

```

```

> **End of IBM Extension**
> **IBM Extension**
TRIML

The TRIML function returns the given string with any leading blanks removed, or the given string with any
leading specified characters removed.

The type of the function is alphanumeric, DBCS or national depending on the class of its argument.

Format:


```cobol

```cobol

```cobol
       FUNCTION TRIML ( argument-1              )

                                    argument-2
```

```

```

argument-1

```cobol

```cobol

```cobol
     Must be a nonnumeric literal, or data item of class alphabetic, alphanumeric, DBCS or national.
     Argument-1 identifies the source string for the trim.
```

```

```

argument-2

```cobol

```cobol

```cobol
     If specified, it must be a nonnumeric literal, or data item of the same class as argument-1. It specifies
     the characters to trim off. If not specified, the trim character defaults to blank.
```

```

```

If argument-2 is not specified, the returned value is an alphanumeric, DBCS or national character string
consisting of the characters of argument-1 with any leading blanks removed. The blank character is a one
byte space character (' ' or X'40') when argument-1 is of class alphanumeric, or one double-byte space
(X'4040') when argument-1 is of class DBCS, or one national space (X'0020' or X'3000') when argument-1
is of class national.

If argument-2 is specified, the returned value is an alphanumeric, DBCS or national character string
consisting of the characters of argument-1 with any leading characters specified in argument-2 removed.

The length of the returned string depends on the content and the class of argument-1. It is the length of
the returned string in number of character positions. If argument-1 is a DBCS or national data item, then
the length is in DBCS or national character positions.

For more information on returned values and examples, see "TRIM" on page 528.
> **End of IBM Extension**
UPPER-CASE


```cobol

```cobol

```cobol
         The UPPER-CASE function returns a character string that is the same length as the argument specified,
         with each lowercase letter replaced by the corresponding uppercase letter.

         The function type depends on the argument types, as follows:
```

```

```

Argument Type                                        Function Type
Alphabetic                                           Alphanumeric
Alphanumeric                                         Alphanumeric
DBCS1                                                DBCS1

Note: 1 IBM Extension

Format                    ( argument-1 )


```cobol

```cobol

```cobol
     FUNCTION UPPER-CASE
```

```

```

argument-1

```cobol

```cobol

```cobol
     Must be class alphabetic or alphanumeric, and must be at least one character in length.
```

```

```

> **IBM Extension**

```cobol

```cobol

```cobol
     Argument-1 can be DBCS or national.
```

```

```

> **End of IBM Extension**
The character string returned has the same length as argument-1.
> **IBM Extension**
UTF8STRING

The UTF8STRING function converts the argument specified into the corresponding UTF-8 string. The
string returned has variable length. Users are advised to allow sufficient length for the receiving argument
returned by this function. The maximum length returns is twice the length of the original argument.

The function type is alphanumeric.

Format

FUNCTION UTF8STRING     ( argument-1 )

argument-1

```cobol

```cobol

```cobol
     Must be alphabetic, alphanumeric, DBCS or national, and must be at least one character in length.
```

```

```

> **End of IBM Extension**
```cobol

```cobol

```cobol
                                                               Procedure Division 533
```

```

```

Compiler-Directing Statements
> **IBM Extension**
*CONTROL (*CBL) Statement


```cobol

```cobol

```cobol
         With the *CONTROL (or *CBL) statement, you can selectively display or suppress the listing of source code
         throughout the source program.
         *CONTROL (*CBL) Statement - Format
```

```

```

*CONTROL                          SOURCE

*CBL                              NOSOURCE .


```cobol

```cobol

```cobol
                                  LIST 1

                                  NOLIST 1

                                  MAP 1

                                  NOMAP 1
```

```

```

Notes:

```cobol

```cobol

```cobol
    1 Syntax-checked only.
```

```

```

For a complete discussion of compiler output, see the IBM Rational Development Studio for i: ILE COBOL
Programmer's Guide.

The *CONTROL and *CBL statements are synonymous.

The characters *CONTROL or *CBL can start in any column beginning with column 8, followed by at
least one space or comma and one or more option keywords. Separate the option keywords with one or
more spaces or commas. This statement must be the only statement on the line, and continuation is not
allowed. The statement can end with a period.

The options you request are handled in the following manner:

1. If SOURCE or NOSOURCE appears more than once in a *CONTROL statement, the last occurrence of
   either option is used.

2. If a *CONTROL NOSOURCE statement is encountered and SOURCE has been requested as a compiler
   option, printing of the source listing is suppressed from this point on. An informational message is
   issued stating that printing of the source has been suppressed.

Afterwards, you can specify *CONTROL SOURCE to resume the printing of the source listing.

   For more information about compiler options, see the IBM Rational Development Studio for i: ILE
   COBOL Programmer's Guide.

3. If *NOSOURCE is requested as a compiler option, output is always inhibited.

4. The *CONTROL statement is in effect only for the source program in which it is written. It does not
   remain in effect across batch compilation of a sequence of source programs.

*CONTROL (*CBL) and the COPY Statement


```cobol

```cobol

```cobol
         A COPY statement bearing the SUPPRESS phrase overrides any *CONTROL or *CBL options contained
         in the copied member, but the compiler remembers *CONTROL and *CBL statements that appear in a
         suppressed COPY member. Once the COPY member has been processed, the last NOSOURCE or SOURCE
         option in it runs.
```

```

```

 Copyright IBM Corp. 1993, 2019                                                                        535
If a COPY statement does not bear the SUPPRESS phrase, *CONTROL and *CBL statements within the
copied member run immediately.
> **End of IBM Extension**
```cobol

```cobol

```cobol
         Prewritten source program entries can be included in a source program at compilation time. Thus, an
         installation can use standard file descriptions, record descriptions, or procedures without recoding them.
         These entries and procedures can then be saved in user-created libraries; they can then be included in
         the source program by means of the COPY statement.

         Compilation of the source program containing COPY statements is logically equivalent to processing all
         COPY statements before processing the resulting source program.

         The effect of processing a COPY statement is that the library text associated with text-name is copied
         into the source program, logically replacing the entire COPY statement, beginning with the word COPY and
         ending with the period, inclusive. When the REPLACING phrase is not specified, the library text is copied
         unchanged.
```

```

```

COPY Statement - Format 1 - Basic                                                  file-name


```cobol

```cobol

```cobol
         COPY Statement - Format 1

                COPY text-name
                                                               OF
                                                               IN library-name- 1
```

```

```

SUPPRESS 2                                              .

```cobol

```cobol

```cobol
            REPLACING phrase
```

```

```

Notes:


```cobol

```cobol

```cobol
    1 Required hyphen between library-name-file-name to qualify.
    2 IBM Extension
```

```

```

text-name

```cobol

```cobol

```cobol
     The text-name is the name of the member to be copied. The text-name must begin with an alphabetic
     character. The first 10 characters of the text-name are used as the member name; these first 10
     characters must, therefore, be unique within one file.
```

```

```

Text-name can be qualified by the library-name and file-name in which it resides. If no file-name is
specified, QCBLLESRC is assumed as the file-name. If the copy member is not found in default file
QCBLLESRC then file QLBLSRC is searched next for the copy member. If the file-name is not qualified
by a library-name, file-name is assumed to reside in a library in the library list. A hyphen is required
between library-name and file-name, with no intervening spaces. For example, to qualify file MYFILE
in library MYLIB code as MYLIB-MYFILE.

The library-name, file-name, and text-name must follow the rules for formation of a program-name.

library-name

```cobol

```cobol

```cobol
     The first 10 characters of the library-name are used as the identifying name; these first 10 characters
     must therefore be unique within the system. To qualify file-name, a hyphen is required between
     library-name and file-name with no intervening spaces.

         Each COPY statement must be preceded by a space and ended with a separator period.

         A COPY statement may appear in the source program anywhere a character string or a separator may
         appear; however, a COPY statement must not be specified within a COPY statement. The resulting copied
         text must not contain a COPY statement.
```

```

```

> **IBM Extension**

```cobol

```cobol

```cobol
         COPY statements can be nested. However, nested COPY statements cannot contain the REPLACING
         phrase, and a COPY statement with the REPLACING phrase cannot contain nested COPY statements.

         A COPY statement may not cause recursion. That is, a COPY member may be named only once in a set of
         nested COPY statements until the end-of-file for that COPY member is reached.
```

```

```

> **End of IBM Extension**
REPLACING Phrase


```cobol

```cobol

```cobol
         When the REPLACING phrase is specified, the library text is copied, and each properly matched
         occurrence of operand-1 or partial-word-1 within the library text is replaced by the associated operand-2
         or partial-word-2.

                                                                                                       Compiler-Directing Statements 537
```

```

```

REPLACING Phrase - Format

REPLACING                                         operand-1 BY operand-2

```cobol

```cobol

```cobol
                                         == partial-word-1 == BY == partial-word-2 ==
           LEADING
           TRAILING
```

```

```

REPLACING                                         operand-1 BY operand-2

```cobol

```cobol

```cobol
                                         == partial-word-1 == BY == partial-word-2 ==
           LEADING
           TRAILING
```

```

```

operand-1, operand-2

```cobol

```cobol

```cobol
     Can be pseudo-text, an identifier, a function-identifier, a literal, or a COBOL word (except the word
     COPY).
     Format

                 == pseudo-text ==

                             identifier

                       function-identifier

                               literal
                                word

                 == pseudo-text ==

                             identifier

                       function-identifier

                               literal

                                word
```

```

```

partial-word-1, partial-word-2

```cobol

```cobol

```cobol
     Can be a partial-word.
```

```

```

In the discussion that follows, when the LEADING or TRAILING keyword of the REPLACING phrase is
specified, each operand of the REPLACING phrase must be a partial-word. Otherwise, each operand can
consist of one of the following items:

 Pseudo-text
 An identifier
 A literal
 A COBOL word (except the word COPY)
 A Function-identifier

pseudo-text

```cobol

```cobol

```cobol
     Pseudo-text is a sequence of text words, comment lines, or separator spaces bounded by, but not
     including, the pseudo-text delimiter (==).

      Pseudo-text-1 refers to pseudo-text when used for operand-1, and pseudo-text-2 refers to pseudo-
       text when used for operand-2.

      Pseudo-text-1 can be one or more text words. It can consist solely of the separator comma or
       separator semicolon. pseudo-text-2 can be zero or more text words. It can consist solely of space
       characters, comment lines, or inline comments.
```

```

```

Pseudo-text-1 must contain at least one text word other than a separator comma or separator
semicolon. Beginning and ending spaces are not included in the text comparison process, and
multiple embedded spaces are considered to be a single space.

Pseudo-text-2 does not need to contain a text word; it may consist solely of space characters and/or
comment lines.

For example, if library-member TEXTA consists of the following entries:

01 AA-DATA.    PIC X(9).
   10 AA-ID    PIC X(1).
   10 AA-TYPE

...the programmer can use the COPY statement to replace pseudo-text as follows:

COPY TEXTA REPLACING ==01 AA-DATA== BY ==05 EE-DATA==.


```cobol

```cobol

```cobol
                               ==AA-ID==  BY ==EE-ID==.

                               ==AA-TYPE== BY ==EE-TYPE==.
```

```

```

...and the resulting text is treated as if it had been written as follows:

05 EE-DATA.    PIC X(9).
   10 EE-ID    PIC X(1).
   10 EE-TYPE

Pseudo-text-1 must contain, as a minimum, a text word. Since text words, by definition, are bounded
by separators, pseudo-text cannot be used to select part of a word for replacement (for example, a
prefix in a data name): a complete text word must be used in order to find a match. It is possible,
however, to simulate the partial replacement of a text word held in the library text, by dividing it into
two or more text words using separators that are used only for matching purposes, and not copied
into the source program. For an example of this method, refer to "Coding Examples" on page 541.
> **IBM Extension**
Pseudo-text-1 or pseudo-text-2 can contain DBCS or national character-strings. Such pseudo-text
cannot be continued across lines.
> **End of IBM Extension**
word

```cobol

```cobol

```cobol
     May be any single COBOL word (except COPY).
```

```

```

For purposes of matching, when operand-1 is an identifier, literal, or word, it is treated, respectively, as
pseudo-text containing only the identifier, literal, or word.

partial-word

```cobol

```cobol

```cobol
     A single text word that is bounded by, but not including, pseudo-text delimiters (==). Both characters
     of each pseudo-text delimiter must appear on one line. However, the text word within a partial-word
     can be continued.
```

```

```

The following rules apply to partial-word-1 and partial-word-2:

 partial-word-1 consists of one text word.
 partial-word-2 consists of zero or one text word.


```cobol

```cobol

```cobol
                                                                                 Compiler-Directing Statements 539
               partial-word-1 and partial-word-2 cannot be an alphanumeric literal, national literal, DBCS literal, or
                DBCS word.
```

```

```

Replacement and Comparison Rules


```cobol

```cobol

```cobol
           1. Arithmetic and logical operators that do not occur as part of an identifier are considered text words
               and may be replaced only through the pseudo-text option.

           2. When a figurative constant is operand-1, it will match only if it appears exactly as it is specified. For
               example, if ALL "AB" is specified in the library text, then "ABAB" is not considered a match; only ALL
               "AB" is considered a match.

           3. Operand-2 is copied in the place of operand-1 unless pseudo-text-2 positioning rules cause the
               replacement to be inserted in a different area.

           4. Any separator comma, semicolon, and/or space preceding the leftmost word in the library text is
               copied into the source program. Beginning with the leftmost library text word and the first operand-1
               or partial-word-1 specified in the REPLACING option, the entire REPLACING operand that precedes
               the keyword BY is compared to an equivalent number of contiguous library text words.

           5. Operand-1 or partial-word-1 matches the library text if, and only if, the ordered sequence of text
               words in operand-1 or partial-word-1 is equal, character for character, to the ordered sequence of
               library words. For matching purposes, each occurrence of a comma or semicolon separator and each
               sequence of one or more space separators is considered to be a single space.

           6. If no match occurs, the comparison is repeated with each successive operand-1 or partial-word-1, if
               specified, until either a match is found or there are no further REPLACING operands.

           7. Whenever a match occurs between operand-1 and the library text, the associated operand-2 is
               copied into the source program. Whenever a match occurs between partial-word-1 and the library
               text word, the matched characters of that library text word are either replaced by partial-word-2 or
               deleted when partial-word-2 consists of zero text words.

           8. When all operands have been compared and no match is found, the leftmost library text word is
               copied into the source program.

           9. The next successive uncopied library text word is then considered to be the leftmost text word,
               and the comparison process is repeated, beginning with the first operand-1 or partial-word-1. The
               process continues until the rightmost library text word has been compared.

         10. Comment lines, inline comments, or blank lines occurring in the library text, pseudo-text-1, or
               partial-word-1 are ignored for purposes of matching; and the sequence of text words in the library
               text, pseudo-text-1, and partial-word-1 is determined by the rules for reference format. Comment
               lines, inline comments, or blank lines appearing in pseudo-text-2 or partial-word-2 are copied into
               the resultant program unchanged whenever pseudo-text-2 or partial-word-2 is placed into the source
               program as a result of text replacement. Comment lines, inline comments, or blank lines appearing
               in library text are copied into the resultant source program unchanged with the following exception:
               a comment line, inline comment, or blank line in library text is not copied if that comment line,
               inline comment, or blank line appears within the sequence of text words that match pseudo-text-1 or
               partial-word-1.

         11. Text words, after replacement, are placed in the source program according to Standard COBOL
               format rules. For more information about the reference format areas, refer to "Reference Format" on
               page 44.

               Each text word copied unaltered from the library will start in the same area of the line in the resultant
               program as it was within the library. As an exception to this rule, however, if a text word that is being
               copied unaltered starts in Area A within the library, and follows another text word in Area A which
               is being replaced by text of a greater length, the unaltered text word will begin in Area B if it will no
               longer fit in Area A.

               Each text word in pseudo-text-2 that is to be placed in the resultant program begins in the same
               area of the resultant program as it appeared in pseudo-text-2. Each identifier-2, literal-2, and word-2
               that is to be placed in the resultant program begins in the same area of the resultant program as the
               library text that is being replaced.
```

```

```

> **IBM Extension**
12. COPY REPLACING does not affect the EJECT, SKIP1/2/3, or TITLE compiler-directing statements.
> **End of IBM Extension**
> **IBM Extension**
COPY Statement - Format 3 - Basic IFS

Copy Statement - Format 3 - Basic IFS

COPY     text-name


```cobol

```cobol

```cobol
         literal-1                       OF                library-name           SUPPRESS 1

                                         IN                        literal-2

                                                     .
         REPLACING phrase
```

```

```

Notes:


```cobol

```cobol

```cobol
    1 IBM Extension
```

```

```

literal-1 and literal-2

```cobol

```cobol

```cobol
     literal-1 is the name of the stream file to copy. If library-name is omitted, the literal is used
     directly: as a file name, a relative path name, or an absolute path name (if the first character is '/'). For
     example:
```

```

```

COPY "MyInc"
COPY "x/MyInc"
COPY "/u/user1/MyInc"
COPY "/QSYS.LIB/QSYSINC.LIB/QCBLLESRC.FILE/JNI.MBR"

literal-2 is treated as the actual path, relative or absolute, from which the copy file text-name or
literal-1 is located.


```cobol

```cobol

```cobol
         text-name
              When text-name is a user-defined Cobol word and an environment variable of that name is defined,
              the value of the environment variable is used as the name of the file containing the copy text. If
              an environment variable of that name is not defined, the copy text is searched for according to the
              following names, in the order specified as follows:

                    1. text-name.cpy
                    2. text-name.CPY
                    3. text-name.cblle
                    4. text-name.CBLLE
                    5. text-name.cblleinc
                    6. text-name.CBLLEINC
                    7. text-name.cbl
                    8. text-name.CBL
                    9. text-name.cob
                    10. text-name.COB
                    11. text-name.MBR
                    12. text-name

         library-name
              When library-name is a user-defined Cobol word, it is treated as an environment variable. The value
              of the environment variable is used as the path from which the copy file, text-name or literal-1 is
              located. If the environment variable is not set, an error occurs. If both library-name and text-name
              are specified, the compiler forms the path name for the copy text by concatenating library-name and
              text-name with a path separator (/) inserted between the two values. For example, suppose you have
              the following setting for COPY MYCOPY OF MYLIB:

                    MYCOPY=mystuff/today.cpy
                    MYLIB=/u/user1

              These settings result in:

                    /u/user1/mystuff/today.cpy

              When library-name is an environment variable that identifies the path from which copy text is to be
              copied, use the ADDENVVAR command such as the following example to define library-name:

                    ADDENVVAR ENVVAR(COPYLIB) VALUE(/u/mystuff/copybooks)

              The name of the environment variable must be uppercase. To specify more than one copy library, set
              the environment variable to multiple path names delimited by : (colon). When library-name is omitted
              and text-name is not an absolute path name, the copy text is searched for in this order:

               1. In the current directory
               2. In the paths specified on the INCDIR parameter
               3. In the paths specified in the SYSLIB environment variable
```

```

```

> **End of IBM Extension**
```cobol

```cobol

```cobol
                                                                                                       Compiler-Directing Statements 561
```

```

```

REPLACE Statement


```cobol

```cobol

```cobol
         The REPLACE statement is used to replace source program text.

         The REPLACE statement can occur anywhere in the source program where a character-string can occur.
         It must be preceded by a separator period except when it is the first statement in a separately compiled
         program. It must be terminated by a separator period.

         The REPLACE statement resembles the REPLACING phrase of the COPY statement, except that it acts on
         the entire source program, not just the text in COPY libraries. It is an easy method of doing simple string
         substitutions.

         REPLACE Statement - Format 1

                 REPLACE
```

```

```

   == pseudo-text-1 == BY == pseudo-text-2 ==

   LEADING                               == partial-word-1 == BY == partial-word-2 ==
   TRAILING

.

Each matched occurrence of pseudo-text-1 is replaced by its corresponding pseudo-text-2 and each
matched occurrence of a LEADING or TRAILING partial-word-1 is replaced by its corresponding partial-
word-2. This process continues until any of the following are met:

 The next occurrence of the REPLACE statement
 End of the program
 REPLACE OFF (see Format 2 below)

REPLACE Statement - Format 2


```cobol

```cobol

```cobol
     REPLACE OFF .
```

```

```

Format 2 ends current text replacement specified by Format 1.

pseudo-text-1, pseudo-text-2

```cobol

```cobol

```cobol
     Pseudo-text is a sequence of text words, comment lines, or separator spaces bounded by, but not
     including, the pseudo-text delimiter (==).

     Pseudo-text-1 must contain at least one text word other than a separator comma or separator
     semicolon. Beginning and ending spaces are not included in the text comparison process, and
     multiple embedded spaces are considered to be a single space.

     Pseudo-text-2 does not need to contain a text word; it may consist solely of space characters and/or
     comment lines.

     Since pseudo-text-1 requires a text word, which must be bounded by separators, pseudo-text cannot
     be used to replace part of a data name (for example, a prefix); the entire data name must be used.
```

```

```

> **IBM Extension**

```cobol

```cobol

```cobol
     Pseudo-text-1 or pseudo-text-2 can contain DBCS or national character-strings. Such pseudo-text
     cannot be continued across lines.
```

```

```

> **End of IBM Extension**
```cobol

```cobol

```cobol
         partial-word-1, partial-word-2

              A single text word that is bounded by, but not including, pseudo-text delimiters (==). Both characters
              of each pseudo-text delimiter must appear on one line. However, the text word within a partial-word
              can be continued.
              The following rules apply to partial-word-1 and partial-word-2:
               partial-word-1 consists of one text word.
               partial-word-2 consists of zero or one text word.
               partial-word-1 and partial-word-2 cannot be an alphanumeric literal, national literal, DBCS literal, or

                DBCS word.
         REPLACE statements are processed after all COPY statements have been processed. COPY must be
         processed first to assemble complete source text. Then, REPLACE can be used to modify that source text,
         performing simple string substitution. REPLACE statements cannot themselves contain COPY statements,
         and the text that results from the processing of a REPLACE statement must not include a REPLACE
         statement.
```

```

```

Replacing Algorithm


```cobol

```cobol

```cobol
         For example, assuming three matched pairs of pseudo-text in a REPLACE statement:
         1. The comparison starts with the leftmost source program text word following the REPLACE statement,

             and with the first pseudo-text-1.
         2. Pseudo-text-1 is compared to an equivalent number of contiguous source program text words

             according to the following rules:
              The comparison is character for character
              Uppercase and lowercase characters are equivalent (except within literals)
              Each occurrence of a separator comma, semicolon, and sequence of one or more spaces is treated

               as a single space
              Comment lines and blank lines are ignored for purposes of matching.
```

```

```

> **IBM Extension**

```cobol

```cobol

```cobol
              Lines containing EJECT, SKIP 1/2/3, or TITLE statements are ignored for purposes of matching (they

               are treated as comment lines)
```

```

```

> **End of IBM Extension**
> **IBM Extension**
TITLE Statement


```cobol

```cobol

```cobol
         The TITLE statement specifies a title to be printed at the top of each page of the source listing produced
         during compilation. The title line is printed below the line containing the identification of the compiler and
         the current release level. The title is left-justified on the title line.
         TITLE Statement - Format

                TITLE literal
                                                   .

         literal
              Must be nonnumeric and may be followed by a separator period. Must not be a figurative constant.
              May be a DBCS literal or national literal.

         The TITLE statement:
          Forces a new page immediately
          Is not printed on the source listing
```

```

```

 Has no other effect on compilation
 Has no effect on program execution.
A title line is produced for each page in the listing produced by the LIST option. This title line uses the last
TITLE statement found in the source statements or the default.
The word TITLE may begin in either Area A or Area B.
The TITLE statement may not be continued on another line.
The TITLE statement may appear anywhere in any of the divisions.
No other statement may appear on the same line as the TITLE statement.
> **End of IBM Extension**
INPUT

```cobol

```cobol

```cobol
     Valid for all files. When this option is specified, the procedure is executed for all files opened in INPUT
     mode that get an error.
```

```

```

OUTPUT

```cobol

```cobol

```cobol
     Valid for all files. When this option is specified, the procedure is executed for all files opened in
     OUTPUT mode that get an error.

                                                      Compiler-Directing Statements 565
         I-O
              Valid for all direct-access files. When this option is specified, the procedure is executed for all files
              opened in I-O mode that get an error.
```

```

```

> **IBM Extension**

```cobol

```cobol

```cobol
              The I-O phrase is also valid for TRANSACTION files.
```

```

```

> **End of IBM Extension**
> **IBM Extension**
EVALUATE


```cobol

```cobol

```cobol
         The EVALUATE directive provides a multi-branch method of choosing the source lines to include in a
         compilation group.
```

```

```

Format 1           literal-1

```cobol

```cobol

```cobol
                 arith-expr-1
     >>EVALUATE
```

```

```

>>WHEN             literal-2

```cobol

```cobol

```cobol
                 arith-expr-2
                                       THROUGH                 literal-3
                                          THRU               arith-expr-3  text-1
```

```

```

>>WHEN OTHER


```cobol

```cobol

```cobol
                               text-2
```

```

```

>>END-EVALUATE---------------------------------------------

>>EVALUATE         literal-1

```cobol

```cobol

```cobol
                 arith-expr-1
```

```

```

>>WHEN             literal-2

```cobol

```cobol

```cobol
                 arith-expr-2
                                       THROUGH                 literal-3
                                          THRU               arith-expr-3  text-1
```

```

```

>>WHEN OTHER


```cobol

```cobol

```cobol
                               text-2
```

```

```

>>END-EVALUATE---------------------------------------------


```cobol

```cobol

```cobol
                                                                           Compiler directives 571
```

```

```

Format 2              >>WHEN constant-conditional-expression-1


```cobol

```cobol

```cobol
     >>EVALUATE TRUE

                                                                text-1
```

```

```

>>WHEN OTHER


```cobol

```cobol

```cobol
                                         text-2
```

```

```

>>END-EVALUATE---------------------------------------------

>>EVALUATE TRUE       >>WHEN constant-conditional-expression-1


```cobol

```cobol

```cobol
                                                                text-1
```

```

```

>>WHEN OTHER


```cobol

```cobol

```cobol
                                         text-2
```

```

```

>>END-EVALUATE---------------------------------------------

For descriptive purposes, in this topic:

 operand-1 refers to literal-1 or arith-expr-1 in format 1, and to the TRUE keyword in format 2.

 operand-2 refers to literal-2 or arith-expr-2 in format 1, and to constant-conditional-expression-1 in
  format 2.

 operand-3 refers to literal-3 or arith-expr-3 in format 1.

All formats:

>>EVALUATE, >>WHEN, >>WHEN OTHER, >>END-EVALUATE

```cobol

```cobol

```cobol
     Must begin on a new line in area A or B and must be specified entirely on that line.
```

```

```

text-1, text-2

```cobol

```cobol

```cobol
     Must begin on a new line and may consist of multiple lines.

     May be any kind of source lines, including compiler directives. text-1 or text-2 may also include COPY
     statements.

     The phrases of a given EVALUATE directive must be specified all in the same library text or all in
     source text. For purposes of this rule, text-1 and text-2 are not considered phrases of the EVALUATE
     directive. A nested EVALUATE directive specified in text-1 or text-2 is considered a new EVALUATE
     directive.
```

```

```

Format 1:

>>EVALUATE

```cobol

```cobol

```cobol
     All operands of one EVALUATE directive must be of the same category. For this rule, an arithmetic
     expression is of category numeric.
```

```

```

literal-1, arith-expr-1

```cobol

```cobol

```cobol
     Selection subjects.
```

```

```

literal-2, literal-3, arith-expr-2, arith-expr-3

```cobol

```cobol

```cobol
     Selection objects.
```

```

```

THROUGH, THRU

```cobol

```cobol

```cobol
     The words THROUGH and THRU are equivalent. If the THROUGH phrase is specified, all selection
     subjects and selection objects must be of category numeric.
```

```

```

arith-expr-1, arith-expr-2, arith-expr-3

```cobol

```cobol

```cobol
     Must be formed in accordance with the arithmetic expression rules as described in "Compile-time
     arithmetic expressions" on page 578.
```

```

```

Format 2:
constant-conditional-expression-1


```cobol

```cobol

```cobol
     Must be formed in accordance with the constant conditional expression rules as described in
     "Constant conditional expressions" on page 576.
```

```

```

General rules

All Formats:

 text-1 and text-2 are not part of the EVALUATE compiler directive line. text-1 and text-2 that are in the
  first true branch of the EVALUATE statement are subject to the matching and replacing rules of the COPY
  statement and REPLACE statement.

 If the END-EVALUATE phrase is reached without any WHEN phrase evaluating to TRUE, or without
  encountering a WHEN OTHER phrase, all lines of text-1 associated with all WHEN phrases are omitted
  from the resultant text.

Format 1:

 The selection subject is compared against the values specified in each WHEN phrase in turn as follows:

  - If the THROUGH phrase is not specified, a TRUE result is returned if the selection subject is equal to

```cobol

```cobol

```cobol
      operand-2.
```

```

```

  - If the THROUGH phrase is specified, a TRUE result is returned if the selection subject is greater than

```cobol

```cobol

```cobol
      or equal to operand-2 and less than or equal to operand-3.
```

```

```

 If a WHEN phrase evaluates to TRUE, all the lines of text-1 associated with that WHEN phrase are
  included in the resultant text. All lines of text-1 associated with other WHEN phrases in that EVALUATE
  directive and all lines of text-2 associated with a WHEN OTHER phrase are omitted from the resultant
  text.

 If no WHEN phrase evaluates to TRUE, all lines of text-2 associated with the WHEN OTHER phrase, if
  specified, are included in the resultant text. All lines of text-1 associated with the other WHEN phrases
  are omitted from the resultant text.

 If literal-1 is an alphanumeric literal, a character-by-character comparison for equality based on the
  binary value of each character's encoding is used. If the literals are of unequal length, they are not
  equal.

Format 2:

 For each WHEN phrase in turn, the constant-conditional-expression-1 is evaluated in accordance with
  the rules in "Constant conditional expressions" on page 576.

 If a WHEN phrase evaluates to TRUE, all lines of text-1 associated with that WHEN phrase are included
  in the resultant text. All lines of text-1 associated with other WHEN phrases of that EVALUATE directive
  and all lines of text-2 associated with a WHEN OTHER phrase are omitted from the resultant text.

 If no WHEN phrase evaluates to TRUE, all lines of text-2 associated with the WHEN OTHER phrase, if
  specified, are included in the resultant text. All lines of text-1 associated with other WHEN phrases are
  omitted from the resultant text.

related references
"COPY Statement" on page 536
"REPLACE Statement" on page 562
> **End of IBM Extension**
> **IBM Extension**
Examples of conditional compilation

Example 1: import boolean compilation variable from outside the source and test it

Suppose that DEFINE(DEBUG) is in effect. In this case, DEBUG refers to a compilation variable of category
boolean with a parameter value of B'1'.

  >>DEFINE DEBUG AS PARAMETER
  . . .
  >>IF DEBUG IS DEFINED


```cobol

```cobol

```cobol
           display "DEBUG: debugging mode is on"
```

```

```

  >>END-IF

Example 2: import numeric variable value from outside the source and test it

Suppose that DEFINE(VAR1=10) is in effect:

>>DEFINE VAR1 AS      PARAMETER      code  should  NOT be included
. . .                 VAR1 + 2       code  should  be included
>>DEFINE VAR2 AS
. . .                 x + 1 *> this
>>IF VAR2 < 12        x - 1 *> this


```cobol

```cobol

```cobol
         compute x =
```

```

```

>>ELSE


```cobol

```cobol

```cobol
         compute x =
```

```

```

>>END-IF

Example 3: use the format 1 EVALUATE directive with numeric compilation variables

  >>DEFINE VAR1 AS 6
  >>DEFINE VAR2 AS 1
  . . .
  >>EVALUATE VAR1
  >>WHEN VAR2 + 2


```cobol

```cobol

```cobol
              compute x = x + 1 *> this code should NOT be included
```

```

```

  >>WHEN 4 THRU 8


```cobol

```cobol

```cobol
              compute x = x - 1 *> this code should be included
```

```

```

  >>WHEN OTHER


```cobol

```cobol

```cobol
              compute x = x * 2 *> this code should NOT be included
```

```

```

  >>END-EVALUATE

Example 4: use the format 2 EVALUATE directive with alphanumeric compilation
variables

>>DEFINE VAR1 AS 'MOO'                 code  should NOT be included
. . .                                  VAR1  IS EQUAL TO 'MOO'
>>EVALUATE TRUE                        code  should be included
>>WHEN VAR2 IS DEFINED


```cobol

```cobol

```cobol
            compute x = x + 1 *> this
```

```

```

>>WHEN VAR1 IS EQUAL TO 'GOO' OR


```cobol

```cobol

```cobol
            compute x = x - 1 *> this
```

```

```

>>END-EVALUATE

Example 5: use OVERRIDE and OFF in the DEFINE directive

  >>DEFINE VAR AS 12
  . . .
  >>DEFINE VAR OFF
  . . .
  >>IF VAR IS DEFINED


```cobol

```cobol

```cobol
           compute x = x + 1 *> this code should NOT be included
```

```

```

  >>ELSE


```cobol

```cobol

```cobol
           compute x = x - 1 *> this code should be included
```

```

```

  >>END-IF


```cobol

```cobol

```cobol
                                                                                 Compiler directives 575
```

```

```

. . .                                    should  NOT be included
>>DEFINE VAR AS 16                       should  be included
. . .
>>DEFINE VAR AS VAR - 2 OVERRIDE
. . .
>>IF VAR IS EQUAL TO 16


```cobol

```cobol

```cobol
         compute x = x + 1 *> this code
```

```

```

>>ELSE


```cobol

```cobol

```cobol
         compute x = x - 1 *> this code
```

```

```

>>END-IF


```cobol

```cobol

```cobol
       Example 6: general use of boolean literals and compilation variables

             >>DEFINE B1 B'1' *> B1 is category boolean
             >>DEFINE B2 B'0' *> B2 is category boolean
             . . .
             >>IF B1 AND B2

                      display "Both B1 and B2 are true" *> not included
             >>ELSE

                 >>IF B1
                          display "Only B1 is true" *> included

                 >>ELSE
                    >>IF B2
                              display "Only B2 is true" *> not included
                    >>ELSE
                              display "Neither B1 nor B2 is true" *> not included
                    >>END-IF

                 >>END-IF
             >>END-IF
```

```

```

> **End of IBM Extension**
> **IBM Extension**
Boolean conditions

A boolean condition determines whether a boolean literal is true or false.

Format          boolean-literal-1

```cobol

```cobol

```cobol
                boolean-literal-1
           NOT
           NOT
```

```

```

boolean-literal-1

```cobol

```cobol

```cobol
     Evaluates to true if it is B'1', and evaluates to false if it is B'0'.

     The condition NOT boolean-literal-1 evaluates to the reverse truth-value of boolean-literal-1.

                                                                                          Compiler directives 577
```

```

```

related references
DEFINE (IBM Rational Development Studio
for i: ILE COBOL Programmer's Guide)
> **End of IBM Extension**
> **IBM Extension**
Compile-time arithmetic expressions


```cobol

```cobol

```cobol
         You can specify a compile-time arithmetic expression in the DEFINE and EVALUATE directives and as
         part of a constant conditional expression, such as those found in IF directives or WHEN phrases of the
         EVALUATE directives.

         Note: In this topic, "literals" also include compilation variables, which means that you can use
         compilation variables in compile-time arithmetic expressions.

         A compile-time arithmetic expression follows the usual arithmetic expression rules, with the following
         exceptions:

          The exponentiation operator shall not be specified.

          All operands shall be integer numeric literals or arithmetic expressions in which all operands are integer
           numeric literals.

          The expression shall be specified in such a way that a division by zero does not occur.

          Intermediate results are computed according to the rules described in "Calculating Precision
           of Intermediate Results" on page 583For that purpose, the integer operands of compile-
           time arithmetic expressions can be considered fixed-point numbers with 0 decimal digits. The
           ARITHMETIC(*NOEXTEND|*EXTEND31|*EXTEND31FULL|*EXTEND63) option setting is taken into
           account when deciding how many digits of precision to maintain for intermediate results.
```

```

```

> **End of IBM Extension**
> **End of IBM Extension**
2. If the value of i + d is an even number less than MAXLENGTH, the compiler converts it to an odd number by

```cobol

```cobol

```cobol
    adding 1.
```

```

```

3. If the value of i + d exceeds 63, system message MCH1202 can result, even if the statement includes the

```cobol

```cobol

```cobol
    SIZE ERROR phrase.
```

```

```

If you think an intermediate result field might exceed MAXLENGTH digits, you can use floating-point
operands (COMP-1 and COMP-2) to avoid truncation.

Integer Functions

These functions always return an integer, and the outer-dmax will always be zero. For those functions
whose arguments must be integer, the inner-dmax will also always be zero.

Table 47 on page 586 summarizes the precision of the function results:

Table 47. Precision of Integer Intrinsic Functions

Function                 Inner Dmax Outer Dmax Function Result

DATE-OF-INTEGER          0                          0                        8-digit integer

DATE-TO-YYYYMMDD         0                          0                        9-digit integer

DAY-OF-INTEGER           0                          0                        7-digit integer

DAY-TO-YYYYDDD           0                          0                        9-digit integer

Table 47. Precision of Integer Intrinsic Functions (continued)

Function              Inner Dmax Outer Dmax                             Function Result

```cobol

```cobol

```cobol
                                                                        9-digit integer
```

```

```

FIND-DURATION         N/A                              0                7-digit integer

```cobol

```cobol

```cobol
                                                                        7-digit integer
```

```

```

INTEGER-OF-DATE       0                                0                9- digit integer

```cobol

```cobol

```cobol
                                                                        3-digit integer
```

```

```

INTEGER-OF-DAY        0                                0                9-digit integer

```cobol

```cobol

```cobol
                                                                        9-digit integer
```

```

```

LENGTH                N/A                              0                9-digit integer

ORD                   N/A                              0

ORD-MAX               N/A                              0

ORD-MIN               N/A                              0

YEAR-TO-YYYY          0                                0

Table 48 on page 587 summarizes the precision of the function results:

Table 48. Precision of Integer Intrinsic Functions

Function         Inner Dmax Outer Dmax Function Result

DATE-OF-INTEGER  0           0                                  8-digit integer

DAY-OF-INTEGER   0           0                                  7-digit integer

FACTORIAL        0           0                                  fixed-point, 30-digit integer

INTEGER-OF-DATE  0           0                                  7-digit integer

INTEGER-OF-DAY   0           0                                  7-digit integer

LENGTH           N/A         0                                  9- digit integer

MOD              0           0                                  integer with as many digits as min(i1 i2)

ORD              N/A         0                                  3-digit integer

INTEGER                      0                                  With a fixed-point argument, result will


```cobol

```cobol

```cobol
                                                                be fixed-point integer with one more

                                                                integer digit than the argument. With a

                                                                floating-point argument, result will be

                                                                fixed-point, 30-digit integer.
```

```

```

INTEGER-PART                 0                                  With a fixed-point argument, result will


```cobol

```cobol

```cobol
                                                                be fixed-point integer with the same

                                                                number of integer digits as the argument.

                                                                With a floating-point argument, result will

                                                                be fixed-point, 30-digit integer.
```

```

```

Table 49 on page 587 summarizes the precision of the function results:

Table 49. Precision of Integer Intrinsic Functions

Function         Inner Dmax                         Outer Dmax Function Result

DATE-OF-INTEGER  0                                  0           8-digit integer

DAY-OF-INTEGER   0                                  0           7-digit integer

FACTORIAL        0                                  0           fixed-point, 30-digit integer

INTEGER-OF-DATE  0                                  0           7-digit integer


```cobol

```cobol

```cobol
                                                                                          Appendixes 587
```

```

```

Table 49. Precision of Integer Intrinsic Functions (continued)

Function        Inner Dmax               Outer Dmax             Function Result

INTEGER-OF-DAY  0                        0                      7-digit integer

LENGTH          N/A                      0                      9- digit integer

MOD             0                        0                      integer with as many digits as min(i1

```cobol

```cobol

```cobol
                                                                i2)
```

```

```

ORD             N/A                      0
ORD-MAX                                                         3-digit integer
ORD-MIN                                  0
INTEGER                                                         9-digit integer

```cobol

```cobol

```cobol
                                         0
                                                                9-digit integer
                                         0
                                                                With a fixed-point argument, result
```

```

```

INTEGER-PART                             0                      will be fixed-point integer with one

```cobol

```cobol

```cobol
                                                                more integer digit than the argument.
                                                                With a floating-point argument, result
                                                                will be fixed-point, 30-digit integer.

                                                                With a fixed-point argument, result
                                                                will be fixed-point integer with the
                                                                same number of integer digits as
                                                                the argument. With a floating-point
                                                                argument, result will be fixed-point,
                                                                30-digit integer.
```

```

```

Mixed Functions

When the compiler handles a mixed function as fixed-point arithmetic, the result will be either integer
or fixed-point with decimals (when any argument is floating-point, the function becomes a floating-point
function and will follow floating-point rules). For MAX, MIN, RANGE, REM,and SUM, the outer-dmax is
always equal to the inner-dmax. To determine the precision of the result returned for these functions,
apply the rules for fixed-point arithmetic to each step in the algorithm used to calculate the function
result.

MAX

1. Assign the first argument to your function result.
2. For each remaining argument:


```cobol

```cobol

```cobol
     a. Compare the algebraic value of your function result with the argument.
     b. Assign the greater of the two to your function result.
```

```

```

MIN

1. Assign the first argument to your function result.
2. For each remaining argument:


```cobol

```cobol

```cobol
     a. Compare the algebraic value of your function result with the argument.
     b. Assign the lesser of the two to your function result.
```

```

```

RANGE

1. Use the steps for MAX to select your maximum argument.
2. Use the steps for MIN to select your minimum argument.
3. Subtract the minimum argument from the maximum.
4. Assign the difference to your function result.

REM

1. Divide argument-1 by argument-2.
2. Remove all noninteger digits from the result of step 1.
3. Multiply the result of step 2 by argument-2.
4. Subtract the result of step 3 from argument-1.
5. Assign the difference to your function result.

SUM

1. Assign the value 0 to your function result.
2. For each argument:


```cobol

```cobol

```cobol
     a. Add the argument to your function result.
     b. Assign the sum to your function result.
```

```

```

> **IBM Extension**
Floating-Point Data and Intermediate Results

Floating-point instructions are used to compute an arithmetic expression if any of the following conditions
are true:

 A receiver or operand in the expression is COMP-1, COMP-2, external floating-point data, or a floating-
  point literal.

 An intrinsic numeric function is a floating-point function.
 The expression is an argument of a floating-point function.

If any operation in an arithmetic expression is computed in floating-point, the entire expression is
computed as if all operands were converted to floating-point and the operations are evaluated using
floating-point instructions.

If an expression is computed in floating-point, double-precision floating-point is used if any receiver
or operand in the expression is not COMP-1, or if a multiplication or exponentiation operation
appears in the expression. Whenever double-precision floating-point is used for one operation in an
arithmetic expression, all operations in the expression are computed as if double-precision floating-point
instructions were used.

Floating-point exponentiations are always evaluated using double-precision floating-point arithmetic.

The value of a negative number raised to a fractional power is undefined. For example, (-2) ** 3 is equal to
-8, but (-2) ** (3.000001) is not defined. When an exponentiation is evaluated in floating-point and there
is a possibility that the value of the exponentiation will be undefined (as in the example above), then the
value of the exponent is evaluated at run time to determine if it is actually an integer.

The floating-point numeric functions will always return a double-precision floating-point value. For a list
of the floating-point and fixed-point functions, see "Types of Numeric Functions" in the IBM Rational
Development Studio for i: ILE COBOL Programmer's Guide.

Arithmetic expressions can appear in contexts other than arithmetic statements. For example, an
arithmetic expression can be used with the IF statement. In such statements, the rules for intermediate
results, floating-point, and double-precision floating-point apply, with the following changes:

 Abbreviated IF statements are handled as though the statements were not abbreviated.
 An explicit relation condition exists when a required relational operator is used to define the comparison

  between two operands (here referred to as comparands). In an explicit relation condition where one or
  both of the comparands is an arithmetic expression, the rules for intermediate results are determined
  by taking into consideration the attributes of both comparands. That is to say, dmax is defined to be the
  maximum number of decimal places defined for any operand of either comparand, except divisors and


```cobol

```cobol

```cobol
                                                                                                                        Appendixes 589
```

```

```

exponents. The rules for floating-point and double-precision floating-point apply if any operand in either
comparand is COMP-1, COMP-2, external floating-point data, or a floating-point literal.

For example, in the statement:

IF operand-1 = expression-1 THEN . . .

  where operand-1 is a data-name defined to be COMP-2, and expression-1 contains only fixed-point
  operands, the rules for floating-point arithmetic apply to expression-1 because it is being compared to a
  floating-point operand.

 When the comparison between an arithmetic expression and either a data item or another arithmetic
  expression is defined without using a relational operator, then no explicit relation condition is said to
  exist. In these cases, the comparison can be rewritten as one or more IF statements with an explicit
  operator. Each IF statement then follows the rules outlined above for an explicit relation condition. For
  example, in the statement:

EVALUATE expression-1      expression-3
   WHEN expression-2 THRU
   WHEN expression-4
   .
   .
   .

END-EVALUATE

the equivalent IF statements are:

IF expression-1 >= expression-2 AND

```cobol

```cobol

```cobol
     expression-1 <= expression-3
```

```

```

IF expression-1 = expression-4

```cobol

```cobol

```cobol
     then for each IF statement, the comparands must be looked at
     to determine if all the arithmetic in that IF statement will
     be fixed-point or floating-point.
```

```

```

> **End of IBM Extension**
Appendix E. ILE COBOL Reserved Word List


```cobol

```cobol

```cobol
         The following sections list all of the reserved words in ILE COBOL.
```

```

```

Visual Key


```cobol

```cobol

```cobol
         The following key identifies the reserved words in the ILE COBOL language:

         Blank
              An ILE COBOL reserved word from Standard COBOL.

         (1)
              An ILE COBOL reserved word that is an IBM extension to the Standard COBOL.

         (2)
              A COBOL reserved word from Standard COBOL that is not used by the ILE COBOL compiler. These
              words should not be used if compatibility is important to an installation. If used, a diagnostic message
              will be issued.

         (3)
              A COBOL reserved word that is not in Standard COBOL and is not supported by the ILE COBOL
              compiler. If used, a diagnostic message will be issued.
```

```

```

Reserved Words                  Reserved Word

```cobol

```cobol

```cobol
                                ACCESS
          Reserved Word         ADD
          ACCEPT                ADVANCING
          ACQUIRE (1)           ALIAS (1)
          ADDRESS (1)           ALLOCATE (1)
          AFTER                 ALPHABETIC
          ALL                   ALPHABETIC-UPPER
          ALPHABET              ALPHANUMERIC-EDITED
          ALPHABETIC-LOWER      ALTER
          ALPHANUMERIC          AND
          ALSO                  APPLY (3)
          ALTERNATE             AREA
          ANY (2)               ARITHMETIC (3)
          ARE                   ASSIGN
          AREAS                 ATTRIBUTE (1)
          ASCENDING             AUTO (1)
          AT                    AUTOMATIC (3)
          AUTHOR                BACKGROUND-COLOUR (1)
          AUTO-SKIP (1)
          BACKGROUND-COLOR (1)

                                                                              Appendixes 599
          Reserved Word                  Reserved Word
          B-AND (3)                      BEEP (1)
          BEFORE                         BELL (1)
          B-EXOR (3)                     BINARY
          BIT (3)                        BITS (3)
          BLANK                          B-LESS (3)
          BLINK (1)                      BLOCK
          B-NOT (3)                      BOOLEAN (3)
          B-OR (3)                       BOTTOM
          BY                             CALL
          CANCEL                         CD (2)
          CF (2)                         CH (2)
          CHARACTER                      CHARACTERS
          CLASS                          CLASS-ID (3)
          CLOCK-UNITS                    CLOSE
          COBOL (2)                      CODE
          CODE-SET                       COL (1)
          COLLATING                      COLUMN
          COMMA                          COMMIT (1)
          COMMITMENT (1)                 COMMON
          COMMUNICATION (2)              COMP
          COMP-0 (3)                     COMP-1 (1)
          COMP-2 (1)                     COMP-3 (1)
          COMP-4 (1)                     COMP-5 (1)
          COMP-6 (3)                     COMP-7 (3)
          COMP-8 (3)                     COMP-9 (3)
          COMP-X (3)                     COMPUTATIONAL
          COMPUTATIONAL-0 (3)            COMPUTATIONAL-1 (1)
          COMPUTATIONAL-2 (1)            COMPUTATIONAL-3 (1)
          COMPUTATIONAL-4 (1)            COMPUTATIONAL-5 (1)
          COMPUTATIONAL-6 (3)            COMPUTATIONAL-7 (3)
          COMPUTATIONAL-8 (3)            COMPUTATIONAL-9 (3)
          COMPUTATIONAL-X (3)            COMPUTE
          CONFIGURATION                  CONNECT (3)
          CONSOLE (1)                    CONTAINED (3)
          CONTAINS                       CONTENT
          CONTINUE                       CONTROL
          CONTROL-AREA (1)               CONTROLS
```

```

```

Reserved Word       Reserved Word
CONVERTING          COPY
CORR                CORRESPONDING
COUNT               CRT (1)
CRT-UNDER (1)       CURRENCY
CURRENT (3)         CURSOR (1)
DATA                DATE
DATE-COMPILED       DATE-WRITTEN
DAY                 DAY-OF-WEEK
DB (3)              DB-ACCESS-CONTROL-KEY (3)
DB-DATA-NAME (3)    DB-EXCEPTION (3)
DB-FORMAT-NAME (1)  DB-RECORD-NAME (3)
DB-SET-NAME (3)     DB-STATUS (3)
DBCS (1)            DBCS-EDITED (1)
DE (2)              DEBUG-CONTENTS
DEBUG-ITEM          DEBUG-LINE
DEBUG-NAME          DEBUG-SUB-1
DEBUG-SUB-2         DEBUG-SUB-3
DEBUGGING           DECIMAL-POINT
DECLARATIVES        DEFAULT (1)
DELETE              DELIMITED
DELIMITER           DEPENDING
DESCENDING          DESCRIBED (1)
DESTINATION (2)     DETAIL (2)
DISABLE (2)         DISCONNECT (3)
DISPLAY             DISPLAY-1 (1)
DISPLAY-2 (3)       DISPLAY-3 (3)
DISPLAY-4 (3)       DISPLAY-5 (3)
DISPLAY-6 (3)       DISPLAY-7 (3)
DISPLAY-8 (3)       DISPLAY-9 (3)
DIVIDE              DIVISION
DOWN                DROP (1)
DUPLICATE (3)       DUPLICATES
DYNAMIC             EBCDIC (1)
EGI (2)             EJECT (1)
ELSE                EMI (2)
EMPTY (3)           EMPTY-CHECK (1)
ENABLE (2)          END


```cobol

```cobol

```cobol
                                                                    Appendixes 601
          Reserved Word                  Reserved Word
          END-ACCEPT (1)                 END-ADD
          END-CALL                       END-COMPUTE
          END-DELETE                     END-DISPLAY (1)
          END-DIVIDE                     END-EVALUATE
          END-IF                         END-INVOKE (1)
          END-JSON (3)                   END-MULTIPLY
          END-OF-PAGE                    END-PERFORM
          END-READ                       END-RECEIVE (2)
          END-RETURN                     END-REWRITE
          END-SEARCH                     END-START
          END-STRING                     END-SUBTRACT
          END-UNSTRING                   END-WRITE
          END-XML (1)                    ENTER
          ENTRY (1)                      ENVIRONMENT
          EOP                            EQUAL
          EQUALS (3)                     ERASE (3)
          ERROR                          ESI (2)
          EVALUATE                       EVERY
          EXCEEDS (3)                    EXCEPTION
          EXCLUSIVE (3)                  EXIT
          EXTEND                         EXTERNAL
          EXTERNALLY-DESCRIBED-KEY (1)   FACTORY (3)
          FALSE                          FD
          FETCH (3)                      FILE
          FILE-CONTROL                   FILE-STREAM (1)
          FILES (3)                      FILLER
          FINAL (2)                      FIND (3)
          FINISH (3)                     FIRST
          FOOTING                        FOR
          FOREGROUND-COLOR (1)           FOREGROUND-COLOUR (1)
          FORMAT (1)                     FREE (1)
          FROM                           FULL (1)
          FUNCTION                       GENERATE
          GET (3)                        GIVING
          GLOBAL                         GO
          GOBACK (1)                     GREATER
          GROUP (2)                      HEADING (2)
```

```

```

Reserved Word     Reserved Word
HIGHLIGHT (1)     HIGH-VALUE
HIGH-VALUES       I-O
I-O-CONTROL       ID (1)
IDENTIFICATION    IF
IN                INDEX
INDEXED           INDEX-1 (3)
INDEX-2 (3)       INDEX-3 (3)
INDEX-4 (3)       INDEX-5 (3)
INDEX-6 (3)       INDEX-7 (3)
INDEX-8 (3)       INDEX-9 (3)
INDIC (1)         INDICATE
INDICATOR (1)     INDICATORS (1)
INHERITS (3)      INITIAL
INITIALIZE        INITIATE
INPUT             INPUT-OUTPUT
INSPECT           INSTALLATION
INTERFACE-ID (3)  INTO
INVALID           INVOKE (1)
IS                JNIENVPTR (3)
JSON (3)          JUST
JUSTIFIED         KANJI (1)
KEEP (3)          KEY
LABEL             LAST
LD (3)            LEADING
LEFT              LEFT-JUSTIFY (1)
LENGTH            LENGTH-CHECK (1)
LESS              LIBRARY (1)
LIKE (1)          LIMIT (2)
LIMITS (2)        LINAGE
LINAGE-COUNTER    LINE
LINE-COUNTER (2)  LINES
LINKAGE           LOCALE (1)
LOCALLY (3)       LOCAL-STORAGE (1)
LOCK              LOWLIGHT (3)
LOW-VALUE         LOW-VALUES
MANUAL (3)        MEMBER (3)
MEMORY            MERGE


```cobol

```cobol

```cobol
                                     Appendixes 603
          Reserved Word                  Reserved Word
          METACLASS (1)                  METHOD (3)
          METHOD-ID (3)                  MINUS (3)
          MODE                           MODIFIED (1)
          MODIFY (3)                     MODULES
          MOVE                           MULTIPLE
          MULTIPLY                       MESSAGE (2)
          NATIONAL                       NATIVE
          NEGATIVE                       NEXT
          NO                             NO-ECHO (1)
          NONE (3)                       NOT
          NULL-KEY-MAP (1)               NULL-MAP (1)
          NULL (1)                       NULLS (1)
          NUMBER                         NUMERIC
          NUMERIC-EDITED                 OBJECT (1)
          OBJECT-COMPUTER                OCCURS
          OF                             OFF
          OMITTED                        ON
          ONLY (3)                       OPEN
          OPTIONAL                       OPTIONS (3)
          OR                             ORDER
          ORGANIZATION                   OTHER
          OUTPUT                         OVERFLOW
          OVERRIDE (3)                   OWNER (3)
          PACKED-DECIMAL                 PADDING
          PAGE                           PAGE-COUNTER (2)
          PARSE (1)                      PERFORM
          PF (2)                         PH (2)
          PICTURE                        PLUS (2)
          PIC                            POINTER
          POSITION                       POSITIVE
          PREFIX (1)                     PRESENT (3)
          PRINTING                       PRIOR (1)
          PROCEDURE                      PROCEDURE-POINTER (1)
          PROCEDURES                     PROCEED
          PROCESS (1)                    PROCESSING (1)
          PROGRAM-ID                     PROMPT (1)
          PROGRAM                        PROPERTY (3)
```

```

```

Reserved Word          Reserved Word
PROTECTED (3)          PURGE (2)
QUEUE (2)              QUOTE
QUOTES                 RANDOM
RD (2)                 READ
READY (3)              REALM (3)
RECEIVE (2)            RECURSIVE (1)
RECONNECT (3)          RECORD
RECORDING (3)          RECORD-NAME (3)
RECORDS                REDEFINES
REEL                   REFERENCE
REFERENCE-MONITOR (3)  REFERENCES
RELATION (3)           RELATIVE
RELEASE                REMAINDER
REMOVAL                RENAMES
REPEATED (3)           REPLACE
REPLACING              REPORT (2)
REPORTING (2)          REPORTS (2)
REPOSITORY (1)         REQUIRED (1)
RERUN                  RESERVE
RESET                  RETAINING (3)
RETRIEVAL (3)          RETRY (3)
RETURN                 RETURNING (1)
RETURN-CODE (1)        REVERSED
REVERSE-VIDEO (1)      REWIND
REWRITE                RF (2)
RH (2)                 RIGHT
RIGHT-JUSTIFY (1)      ROLLBACK (1)
ROLLING (1)            ROUNDED
RUN                    SAME
SCREEN (1)             SD
SEARCH                 SECTION
SECURE (1)             SECURITY
SEGMENT (2)            SEGMENT-LIMIT
SELECT                 SELF (3)
SEND (2)               SENTENCE
SEPARATE               SEQUENCE
SEQUENTIAL             SET


```cobol

```cobol

```cobol
                                        Appendixes 605
          Reserved Word                  Reserved Word
          SHARED (3)                     SHARING (3)
          SIGN                           SIZE
          SKIP1 (1)                      SKIP2 (1)
          SKIP3 (1)                      SORT
          SORT-MERGE                     SORT-RETURN (1)
          SOURCE (2)                     SOURCE-COMPUTER
          SPACE                          SPACE-FILL (1)
          SPACES                         SPECIAL-NAMES
          STANDARD                       STANDARD-1
          STANDARD-2                     STANDARD-DECIMAL (3)
          START                          STARTING (1)
          STATUS                         STOP
          STORE (3)                      STRING
          SUB-QUEUE-1 (2)                SUB-QUEUE-2 (2)
          SUB-QUEUE-3 (2)                SUB-SCHEMA (3)
          SUBFILE (1)                    SUBSTITUTE (1)
          SUBTRACT                       SUM (2)
          SUPER (3)                      SUPPRESS
          SYMBOLIC                       SYNC
          SYNCHRONIZED                   SYSIN (1)
          SYSOUT (1)                     TABLE (2)
          TALLYING                       TAPE
          TENANT (3)                     TERMINAL
          TERMINATE (2)                  TEST
          TEXT (2)                       THAN
          THEN                           THROUGH
          THRU                           TIME
          TIMES                          TITLE (1)
          TO                             TOP
          TRAILING                       TRAILING-SIGN (1)
          TRANSACTION (1)                TRUE
          TYPE                           TYPEDEF (1)
          UNDERLINE (1)                  UNEQUAL (3)
          UNIT                           UNSTRING
         UNTIL                           UP
         UPDATE (1)                      UPON
         USAGE                           USAGE-MODE (3)
```

```

```

Reserved Word      Reserved Word
USE                USING
VALID (3)          VALIDATE (3)
VALUE              VALUES
VARYING            VLR (1)
WAIT (3)           WHEN
WHEN-COMPILED (1)  WITH
WITHIN (3)         WORDS
WORKING-STORAGE    WRITE
WRITE-ONLY (3)     XML (1)
XML-CODE (1)       XML-EVENT (1)
XML-NTEXT (1)      XML-TEXT (1)
ZERO               ZEROES
ZERO-FILL (1)      ZEROS
<                  <=
+                  *
**                 -
/                  >
>=                 =

Appendix F. File Structure Support Summary and Status Key
Values

File Structure Support Tables


```cobol

```cobol

```cobol
         Table 50 on page 608 lists the required and optional entries for various types of file structures
         supported. Any file with a device type of disk can be assigned to a database or non-database auxiliary
         storage file. The codes used are as follows:

         .
              Not applicable

         B
              Optional for a work station that supports subfiles

         C
              Optional entry, treated as comments only

         D
              Optional for file assigned to DATABASE-, not allowed if not assigned to a database file

         I
              Optional for a file opened for input or input-output

         J
              Optional for a file opened for input-output

         O
              Optional

         R
              Required

                                  Appendixes 607
```

```

```

S

```cobol

```cobol

```cobol
     Required for a work station that supports subfiles
```

```

```

X

```cobol

```cobol

```cobol
     Required; syntax checked, but treated as documentation
```

```

```

Table 51 on page 611 and Table 52 on page 612 contain status key values and their meanings.

Table 50. File Structure Support                        Pri Ta Di Di Di Di Di Di Di W Di Fo
Device Type

```cobol

```cobol

```cobol
                                                        nt pe sk sk sk sk sk sk sk or sk rm
```

```

```

RERUN...RECORDS
SAME                                                    er     Se Re Re Re ID ID ID kst ett at

   AREA                                                        q l S l R l D X X X ati e Fil
   RECORD AREA
   SORT AREA                                                   eq an yn Se Ra Dy on          e
   SORT MERGE AREA
MULTIPLE FILE TAPE                                             do a q nd na
COMMITMENT CONTROL
SELECT                                                         m mi  om mi
   ASSIGN
   OPTIONAL                                                    c     c
   ORGANIZATION

```cobol

```cobol

```cobol
                                         Environment Division
       SEQUENTIAL
       RELATIVE                                         CCCCCCCCCCCC
       INDEXED
       TRANSACTION                                      OOOOOOOOOOOO
```

```

```

   ACCESS

```cobol

```cobol

```cobol
       SEQUENTIAL                                       CCCCCCCCCCCC
       RANDOM
       DYNAMIC                                          OOOOOOOOOOOO
```

```

```

   RESERVE
   RELATIVE KEY                                         . CC. . . . . . . . .
   RECORD KEY
   DUPLICATES                                           . CC. . . . . . . . .
   FILE STATUS
   CONTROL-AREA                                         . C. . . . . . . . . .

LABEL RECORDS                                           . . DDDDDDD. . .
   STANDARD
   OMITTED                                              RRRRRRRRRRRR


```cobol

```cobol

```cobol
                                                        RRRRRRRRRRRR

                                                        . . IIII. . . . . .

                                                        OOORRRRRRROO

                                                        OOO. . . . . . . OO

                                                        . . . RRR. . . . . .

                                                        . . . . . . RRR. . .

                                                        . . . . . . . . . R. .

                                                        OOOORRORROOO

                                                        OOOO. . O. . OOO

                                                        . . . . R. . R. . . .

                                                        . . . . . R. . RS. .

                                                        CCCCCCCCC. CC

                                                        . . . ORR. . . S . .

                                                        . . . . . . RRR. . .

                                                        . . . . . . DDD. . .

                                                        OOOOOOOOOOOO

                                                        . . . . . . . . . O. .

                                         Data Division

                                                        XRXXXXXXXXXX

                                                        . ORRRRRRRORR

                                                        RO. . . . . . . O. .
```

```

```

Table 50. File Structure Support (continued)  Pri Ta Di Di Di Di Di Di Di W Di Fo
Device Type

```cobol

```cobol

```cobol
                                              nt pe sk sk sk sk sk sk sk or sk rm
```

```

```

VALUE OF
BLOCK CONTAINS                                er                  Se Re Re Re ID ID ID kst ett at
RECORD CONTAINS
DATA RECORDS                                                      q l S l R l D X X X ati e Fil
CODE-SET
LINAGE                                                            eq an yn Se Ra Dy on  e

OPEN                                                              do a q nd na
   INPUT
   OUTPUT                                                         m mi  om mi
   I-O

```cobol

```cobol

```cobol
       NO REWIND                                                  c     c
```

```

```

   REVERSED
   EXTEND                                     CCCCCCCCCCCC

CLOSE                                         OOOOOOOOOOOO
   REEL/UNIT

```cobol

```cobol

```cobol
       REMOVAL                                OOOOOOOOOOOO
       NO REWIND
```

```

```

   NO REWIND                                  OOOOOOOOOOOO
   WITH LOCK

```cobol

```cobol

```cobol
                                              . O. . . . . . . . O.
```

```

```

READ
   NEXT                                       O. . . . . . . . . . .
   FIRST
   LAST                                       Procedure Division
   PRIOR
   INTO                                       RRRRRRRRRRRR
   WITH NO LOCK
   KEY IS                                     . OOOOOOOO. O.
   AT END
   NOT AT END                                 ROOOOOOOO. OO
   INVALID KEY
   NOT INVALID KEY                            . . OOOOOOOR. .
   FORMAT
   NULL-KEY-MAP                               . I. . . . . . . . . .
   NULL-MAP

```cobol

```cobol

```cobol
                                              . I. . . . . . . . . .

                                              . OO. . . . . . . . O

                                              RRRRRRRRRRRR

                                              . O. . . . . . . . . .

                                              . O. . . . . . . . . .

                                              . O. . . . . . . . . .

                                              . O. . . . . . . . . .

                                              OOOOOOOOOOOO

                                              . IIIIIIIIII.

                                              . . . . . I. . I. . .

                                              . . . . . . . . D. . .

                                              . . . . . . . . D. . .

                                              . . . . . . . . D. . .

                                              . IIIIIIIIII.

                                              . . JJJJJJJ. . .

                                              . . . . . . . II. . .

                                              . III. II. III.

                                              . III. II. III.

                                              . . . . I I . I I B. .

                                              . . . . I I . I I B. .

                                              . . D. . . DDDJ . R

                                              . . . . . . DDD. . .

                                              . . DDDDDDD. . .

                                                                        Appendixes 609
```

```

```

 Table 50. File Structure Support (continued)  Pri Ta Di Di Di Di Di Di Di W Di Fo
 Device Type

```cobol

```cobol

```cobol
                                               nt pe sk sk sk sk sk sk sk or sk rm
    NEXT MODIFIED
    SUBFILE                                    er  Se Re Re Re ID ID ID kst ett at
    INDICATORS
    TERMINAL                                       q l S l R l D X X X ati e Fil
    NO DATA
```

```

```

 WRITE                                             eq an yn Se Ra Dy on  e

```cobol

```cobol

```cobol
    FROM
    INVALID KEY                                    do a q nd na
    NOT INVALID KEY
    ADVANCING                                      m mi  om mi
    AT END-OF-PAGE
    NOT AT END-OF-PAGE                             c     c
    FORMAT
    NULL-KEY-MAP                               . . . . . . . . . B. .
    NULL-MAP
    STARTING                                   . . . . . . . . . B. .
    ROLLING
    INDICATORS                                 . . . . . . . . . J. .
    SUBFILE
    TERMINAL                                   . . . . . . . . . O. .
```

```

```

 START

```cobol

```cobol

```cobol
    KEY                                        . . . . . . . . . O. .
    INVALID KEY
    NOT INVALID KEY                            OOOOOOOOOOOO
    FORMAT
    NULL-KEY-MAP                               OOOOOOOOOOOO
```

```

```

 REWRITE

```cobol

```cobol

```cobol
    FROM                                       . . . OOOOOOB. .
    INVALID KEY
    NOT INVALID KEY                            . . . OOOOOOB. .
    FORMAT
    NULL-KEY-MAP                               O. . . . . . . . . . .
    NULL-MAP
    INDICATORS                                 O. . . . . . . . . . .
    SUBFILE
                                               O. . . . . . . . . . .

                                               . . D. . . DDDR. R

                                               . . . . . . DDD. . .

                                               . . DDDDDDD. . .

                                               . . . . . . . . . O. .

                                               . . . . . . . . . O. .

                                               . . . . . . . . . O. .

                                               . . . . . . . . . B. .

                                               . . . . . . . . . O. .

                                               . . . O. OO. O. . .

                                               . . . O. OO. O. . .

                                               . . . O. OO. O. . .

                                               . . . O. OO. O. . .

                                               . . . . . . DDD. . .

                                               . . . . . . DDD. . .

                                               . . OOOOOOOB. .

                                               . . OOOOOOOB. .

                                               . . . . OO. OOB. .

                                               . . . . OO. OOB. .

                                               . . . . . . . DDB. .

                                               . . . . . . DDD. . .

                                               . . DDDDDDD. . .

                                               . . . . . . . . . B. .

                                               . . . . . . . . . S. .
```

```

```

Table 50. File Structure Support (continued)               Pri Ta Di Di Di Di Di Di Di W Di Fo
Device Type

```cobol

```cobol

```cobol
                                                           nt pe sk sk sk sk sk sk sk or sk rm
```

```

```

   TERMINAL
DELETE                                                     er  Se Re Re Re ID ID ID kst ett at

   NULL-KEY-MAP                                                q l S l R l D X X X ati e Fil
   INVALID KEY
   NOT INVALID KEY                                             eq an yn Se Ra Dy on                       e
   FORMAT
USE                                                            do a q nd na
   EXCEPTION/ERROR
   FOR DEBUGGING                                               m mi                 om mi
COMMIT
ROLLBACK                                                                         c  c
ACQUIRE
DROP                                                       . . . . . . . . . O. .


```cobol

```cobol

```cobol
                                                           . . . OOOOOO. . .

                                                           . . . . . . DDD. . .

                                                           . . . . OO. OO. . .

                                                           . . . . OO. OO. . .

                                                           . . . . . . . DD. . .

                                                           OOOOOOOOOOOO

                                                           OOOOOOOOOOOO

                                                           OOOOOOOOOOOO

                                                           . . DDDDDDD. . .

                                                           . . DDDDDDD. . .

                                                           . . . . . . . . . O. .

                                                           . . . . . . . . . O. .

    Return codes are set by the system after transaction I-O, which involves ICF files or DISPLAY files.

    For more information about return codes, see the IBM Rational Development Studio for i: ILE COBOL
    Programmer's Guide.
```

```

```

Table 51. File Status Keys and Corresponding Return Codes

File    Major   Minor Return Code             Explanation
Status  Return
Key     Code

00      00      xx                            Normal completion (operation was successful).

```cobol

```cobol

```cobol
                                              No data received.
        03      xx except 09)                 Acquire operation attempted to acquire an already
                                              active session or device.
        08      00                            File has been dynamically created for OPEN OUTPUT.
                                              (See the OPTION(*CRTF) parameter description
        09      00                            on the CRTCBLMOD command in the
                                              ILE COBOL Programmer's Guide
                                              for further information about dynamic file creation.)
```

```

```

0A      02      xx                            Job being cancelled (controlled).


```cobol

```cobol

```cobol
        03      09
```

```

```

10      11      00                            Read-from-invited-program-device rejected; no invites

```cobol

```cobol

```cobol
                                              outstanding.
```

```

```

30      80      xx                            Permanent system error. The session has been ended.

```cobol

```cobol

```cobol
                                              Permanent device or session error.
```

```

```

92      81      xx                            Open or acquire failed; session was not started.

9C      82      xx


```cobol

```cobol

```cobol
                                                                                    Appendixes 611
```

```

```

Table 51. File Status Keys and Corresponding Return Codes (continued)

File    Major   Minor Return Code        Explanation
Status  Return
Key     Code

9G      34      xx                       Output exception to device or session.

9I      04      xx                       Output exception to device or session.

9K      83      E0                       Format not found.

9N      83      xx (except E0)           Session error. Session is still active.

File Status Key Values and Meanings


```cobol

```cobol

```cobol
         For information about error handling, refer to the "Error and Exception Handling" section in the IBM
         Rational Development Studio for i: ILE COBOL Programmer's Guide.

    Table 52. File Status Key Values

    High    Meaning  Low                 Meaning
    Order            Order
    Digit            Digit               Nofurther information

    0       Successful 0                 The READ statement was successfully executed, but a duplicate
                                         key was detected. That is, the key value for the current key of
            Completion 2                 reference was equal to the value of the key in the next record. For
                                         information about enabling file status 02 see the accompanying
                     4                   notes under the READ statement.
                     5
                                         An attempt was made to read a record that is larger than the
                     7                   largest, or smaller than the smallest record allowed by the RECORD
                     A                   IS VARYING clause of the associated file-name.

                     M                   An OPEN statement is successfully executed, but the referenced
                     P                   optional file is not present at the time the OPEN statement is
                     Q                   executed. If the open mode is I-O or EXTEND, the file has been
                                         created. CPF4101, CPF4102, CPF4103, CPF4207, CPF9812.

                                         For a CLOSE statement with the NO REWIND, REEL/UNIT, or FOR
                                         REMOVAL phrase or for an OPEN statement with the NO REWIND
                                         phrase, the referenced file was on a non-reel/unit medium.

                                         Job ended in a controlled manner by CL command ENDJOB,
                                         PWRDWNSYS, ENDSYS, or ENDSBS CPF4741. Escape message
                                         sent during an accept input operation, READ from invited program
                                         device (multiple device listings only).

                                         Last record written to a subfile. CPF5003

                                         The file has been opened successfully, but it contains null-capable
                                         fields and the ASSIGN clause does not specify ALWNULL and
                                         device-type DATABASE.

                                         A CLOSE statement for a sequentially-processed relative file was
                                         successfully executed. The file was created with the *INZDLT and
                                         *NOMAX options, so its boundary has been set to the number of
                                         records written.
```

```

```

Table 52. File Status Key Values (continued)

High   Meaning     Low    Meaning
Order              Order
Digit              Digit

1      At end      0      A sequential READ statement was attempted and no next logical


```cobol

```cobol

```cobol
       conditions         record existed in the file because the end of the file had been

                          reached (no invites outstanding) CPF4740, CPF5001, CPF5025.

                   2                          IBM Extension

                          No modified subfile record found. CPF5037
```

```

```

> **End of IBM Extension**
---

```cobol

```cobol

```cobol
                   4      A sequential READ statement was attempted for a relative file and

                          the number of significant digits in the relative record number was

                          larger than the size of the relative key data item described for the

                          file.
```

```

```

2      Invalid key 1      A sequence error exists for a sequentially accessed indexed file.


```cobol

```cobol

```cobol
                          The prime record key value has been changed by the program

                          between the successful execution of a READ statement and the

                          execution of the next REWRITE statement for that file, or the

                          ascending requirements for successive record key values were

                          violated.

                          Alternatively, the program has changed the record key value
                          between a successful READ and subsequent REWRITE or DELETE
                          operation on a randomly or dynamically-accessed file with
                          duplicate keys.

                   2      An attempt was made to write a record that would create a

                          duplicate key in a relative file; or an attempt was made to write

                          or rewrite a record that would create a duplicate prime record

                          key in an indexed file. CPF4759, CPF5008, CPF5026, CPF5034,

                          CPF5084, CPF5085.

                   3      An attempt was made to randomly access a record that does

                          not exist in the file. CPF5001, CPF5006, CPF5013, CPF5020,

                          CPF5025.

                   4      An attempt was made to write beyond the externally defined

                          boundaries of a relative or indexed file. Or, a sequential WRITE

                          statement was attempted for a relative file and the number of

                          significant digits in the relative record number was larger than the

                          size of the relative record key data item described for the file.

                          CPF5006, CPF5018, CPF5021, CPF5043, CPF5272.

                                                                     Appendixes 613
```

```

```

Table 52. File Status Key Values (continued)

High   Meaning  Low                      Meaning
Order           Order
Digit           Digit

3      Permanent 0                       No further information CPF4192, CPF5101, CPF5102, CPF5129,


```cobol

```cobol

```cobol
       error                             CPF5030, CPF5143.

       condition 4                       A permanent error exists because of a boundary violation;

                                         an attempt was made to write beyond the externally-defined

                                         boundaries of a sequential file. CPF5116, CPF5018, CPF5272 if

                                         organization is sequential.

                5                        An OPEN statement with the INPUT, I-O, or EXTEND phrase was

                                         attempted on a non-optional file that was not present. CPF4101,

                                         CPF4102, CPF4103, CPF4207, CPF9812.

                7                        An OPEN statement was attempted on a file that would not

                                         support the open mode specified in the OPEN statement. Possible

                                         violations are:

                                          The EXTEND or OUTPUT phrase was specified but the file would
                                           not support write operations.

                                          The I-O phrase was specified but the file would not support the
                                           input and output operations permitted.

                                          The INPUT phrase was specified but the file would not support
                                           read operations.

                                         CPF4194.

                8                        An OPEN statement was attempted on a file previously closed with

                                         lock.

                9                        The OPEN statement was unsuccessful because a conflict was

                                         detected between the fixed file attributes and the attributes

                                         specified for that file in the program. The possible causes are:

                                          The minimum record length specified by the program is less
                                           than the minimum record length required for the file. Level check
                                           error. CPF4131.

                                          The file specifies the ALTERNATE RECORD KEY clause and one of
                                           the following errors was detected:

                                         1. The field(s) in the database file that is to be used as an
                                            alternate record key is invalid.

                                         2. The database file is a Distributed Data Management (DDM)
                                            file.

                                         3. The database file allows it open data path to be shared.

                                         4. The DUPLICATES clause specified for each key in the program
                                            does not match the duplicates attribute of the database file.
                                            This includes the primary key.
```

```

```

Table 52. File Status Key Values (continued)

High   Meaning  Low    Meaning
Order           Order
Digit           Digit

4      Logic error 1   An OPEN statement was attempted for a file in the open mode.


```cobol

```cobol

```cobol
       condition 2     A CLOSE statement was attempted for a file that was already

                       closed.

                3      For a sequential file in the sequential access mode, the last

                       input-output statement executed for the associated file prior to

                       the execution of a REWRITE statement was not a successfully

                       executed READ statement. For relative and indexed files in the

                       sequential access mode, the last input-output statement executed

                       for the file prior to the execution of a DELETE or REWRITE

                       statement was not a successfully executed READ statement.

                4      A boundary violation exists because an attempt was made to

                       rewrite a record to a file and the record was not the same size

                       as the record being replaced. An attempt was made to write or

                       rewrite a record that is larger than the largest, or smaller than the

                       smallest record allowed by the RECORD IS VARYING clause of the

                       associated file-name.

                6      A sequential READ, READ NEXT or READ PRIOR statement was

                       attempted on a file open in the input or I-O mode and no valid

                       next record had been established because the preceding START

                       statement was unsuccessful, or the preceding READ statement

                       was unsuccessful or caused an at end condition. CPF5001,

                       CPF5025, CPF5183.

                7      The execution of a READ or START statement was attempted on a

                       file not open in the input or I-O mode.

                8      The execution of a WRITE statement was attempted on a

                       sequential file not open in the output, or extend mode. The

                       execution of a WRITE statement was attempted on an indexed or

                       relative file not open in the I-O, output, or extend mode.

                9      The execution of a DELETE or REWRITE statement was attempted

                       on a file not open in the I-O mode.

                                                                Appendixes 615
```

```

```

Table 52. File Status Key Values (continued)

High   Meaning  Low                      Meaning
Order           Order
Digit           Digit

9      Other errors 0                    Other errors:


```cobol

```cobol

```cobol
                                          File not found

                                          Member not found

                                          The file specifies the ALTERNATE RECORD KEY clause and one of
                                           the following errors was detected:

                                            1. A conflict was detected between an alternate record key open
                                               identifier and an existing one.

                                            2. A permanent index cannot be found and the CRTARKIDX
                                               option was not specified.

                                            3. The maximum number (156) of contiguous DDS fields used to
                                               form an alternate record key was exceeded.

                                          Unexpected I-O exceptions

                                         CPF4101, CPF4102, CPF4103 if a USE is applicable for the file
                                         (on OPEN OUTPUT, non-optional file). The following exceptions are
                                         monitored generically:

                                          CPF4101 through CPF4399
                                          CPF4501 through CPF4699
                                          CPF4701 through CPF4899
                                          CPF5001 through CPF5099
                                          CPF5101 through CPF5399
                                          CPF5501 through CPF5699

                                         These exceptions are caught, and FILE STATUS is set to 90.

                1                        Undefined or unauthorized access type CPF2207, CPF4104,

                                         CPF4236, CPF4238, CPF5057, CPF5109, CPF5134, CPF5279.

                2                        Logic error:

                                          File locked
                                          File already open
                                          I-O to closed file
                                          READ after end of file
                                          CLOSE on unopened file

                                         CPF4106, CPF4132, CPF4740, CPF5067, CPF5070, CPF5119,
                                         CPF5145, CPF5146, CPF5149, CPF5176, CPF5209.

                4                        No file position indicator REWRITE/DELETE when not sequential

                                         access, and last operation was not a successful READ.
```

```

```

Table 52. File Status Key Values (continued)

High   Meaning  Low    Meaning
Order           Order
Digit           Digit

9      Other errors 5  Invalid or incomplete file information (1) Duplicate keys specified


```cobol

```cobol

```cobol
                       in COBOL program. The file has been successfully opened, but

                       indexed database file created with unique key; or (2) Duplicate

                       keys not specified in COBOL program, and indexed database file

                       created allowing duplicate keys.

                9      Undefined (display or ICF).

                C      Acquire failed; session was not started.

                D      Record is locked CPF5027, CPF5032.

                G      Output exception to device or session.

                H      ACQUIRE operation failed. Resource owned by another program, or

                       unavailable. (9H is the result when an ACQUIRE operation causes

                       any of the operating system exceptions monitored for 90, or 9N to

                       occur.)

                I      WRITE operation failed CPF4702, CPF4737, CPF5052, CPF5076.

                K      Invalid format-name; format not found. CPF5022, CPF5023,

                       CPF5053, CPF5054, CPF5121, CPF5152, CPF5153, CPF5186,

                       CPF5187.

                                                                 Appendixes 617
```

```

```

Table 52. File Status Key Values (continued)

High   Meaning      Low                  Meaning
Order               Order
Digit               Digit

9      Other errors N                    Temporary (potentially recoverable) hardware I-O error. (Error


```cobol

```cobol

```cobol
                                         during communication session.) CPF4145, CPF4146, CPF4193,

                                         CPF4229, CPF4291, CPF4299, CPF4354, CPF4526, CPF4542,

                                         CPF4577, CPF4592, CPF4602, CPF4603, CPF4611, CPF4612,

                                         CPF4616, CPF4617, CPF4622, CPF4623, CPF4624, CPF4625,

                                         CPF4628, CPF4629, CPF4630, CPF4631, CPF4632, CPF4705,

                                         CPF5013, CPF5107, CPF5128, CPF5166, CPF5198, CPF5280,

                                         CPF5282, CPF5287, CPF5293, CPF5352, CPF5353, CPF5517,

                                         CPF5524, CPF5529, CPF5530, CPF5532, CPF5533, CPF5257.

                    P                    OPEN failed because file cannot be placed under commitment

                                         control CPF4293, CPF4326, CPF4327, CPF4328, CPF4329.

                    Q                    An OPEN statement for a randomly- or dynamically-accessed

                                         relative file failed because its size was *NOMAX. Change the file

                                         size (for example, using CHGPF) to the size you expect, and submit

                                         the program again.

                    R                    Referential integrity error. CPF502D, CPF502E, CPF503A.

                    S                    REWRITE or DELETE failed because last READ operation specified

                                         NO LOCK.

                    T                    Trigger program exception. CPF502B

                    U                    Cannot complete READ PRIOR because records are left in block

                                         from READ NEXT, or vice versa. CPF5184.

                                         Close the file, then open it again.

                    W                    Check constraint exception. CPF502F.

                    X                    OPEN failed because the file type is not supported in a

                                         multithreaded job. Change the file type to DATABASE, PRINTER

                                         (spool file only), or a DDM file of type *IP and submit the program

                                         again. CPF4380.

                    Y                    OPEN failed because the auxiliary storage pool (ASP) device where

                                         the file is located is not available. CPF980B.

                    Z                    An OPEN statement or input-output statement failed because DB2

                                         Mirror replication for the file is currently blocked. CPF411F.
```

```

```

Attribute Data Formats


```cobol

```cobol

```cobol
         The layouts and values of the attribute data are system dependent. The following formats are for the ILE
         COBOL language.

         For a complete list of device types and layouts, refer to the Db2 for i section of the Database and
         File Systems category in the IBM i Information Center at this Web site - http://www.ibm.com/systems/i/
         infocenter/.
```

```

```

   01 DISPLAY-ICF-ATTRIBUTES.

   02 PROGRAM-DEVICE-NAME                PIC X(10).

```cobol

```cobol

```cobol
                                         PIC X(10).
```

```

```

   02 DEVICE-DESCRIPTION-NAME            PIC X(10).

```cobol

```cobol

```cobol
                                         PIC X.
```

```

```

   02 USER-ID

   02 DEVICE-CLASS

*      D - DISPLAY

*  I - ICF

*  U - UNKNOWN

   02 DEVICE-TYPE            PIC X(6).

*  '  ' - UNKNOWN

*  '3179 ' - 3179 DISPLAY

*  '317902' - 3179 MOD 2 DISPLAY

*  '3180 ' - 3180 DISPLAY

*  '3196A ' - 3196 MOD A1/A2 DISPLAY

*  '3196B ' - 3196 MOD B1/B2 DISPLAY

*  '3197C1' - 3197 MOD C1 DISPLAY

*  '3197C2' - 3197 MOD C2 DISPLAY

*  '3197D1' - 3197 MOD D1 DISPLAY

*  '3197D2' - 3197 MOD D2 DISPLAY

*  '3197W1' - 3197 MOD W1 DISPLAY

*  '3197W2' - 3197 MOD W2 DISPLAY

*  '3270 ' - 3270 DISPLAY

*  '3476EA' - 3476 MOD EA DISPLAY

*  '3476EC' - 3476 MOD EC DISPLAY

*  '3477FG' - 3477 MOD FG DISPLAY

*  '3477FA' - 3477 MOD FA DISPLAY

*  '3477FC' - 3477 MOD FC DISPLAY

*  '3477FD' - 3477 MOD FD DISPLAY

*  '3477FW' - 3477 MOD FW DISPLAY

*  '3477FE' - 3477 MOD FE DISPLAY

*  '525111' - 5251 DISPLAY

*  '5291 ' - 5291 DISPLAY

*  '5292 ' - 5292 DISPLAY

*  '529202' - 5292 MOD 2 DISPLAY

*  '5555B1' - 5555 MOD B01 DISPLAY

*  '5555C1' - 5555 MOD C01 DISPLAY

*  '5555E1' - 5555 MOD E01 DISPLAY

*  '5555F1' - 5555 MOD F01 DISPLAY

*  '5555G1' - 5555 MOD G01 DISPLAY

*  '5555G2' - 5555 MOD G02 DISPLAY

*  '3486BA' - 3486 MOD BA DISPLAY

*  '3487HA' - 3487 MOD HA DISPLAY

*  '3487HG' - 3487 MOD HG DISPLAY

*  '3487HW' - 3487 MOD HW DISPLAY

*  '3487HC' - 3487 MOD HC DISPLAY

*  'DHCF77' - 3277 DHCF DISPLAY

*  'DHCF78' - 3278 DHCF DISPLAY

*  'DHCF79' - 3279 DHCF DISPLAY

*  'APPC ' - ADVANCED-PROGRAM-TO-PROGRAM COMMUNICATIONS DEVICE

*  'ASYNC ' - ASYNCHRONOUS COMMUNICATION DEVICE

*  'BSC ' - BISYNCHRONOUS COMMUNICATION

*  'BSCEL ' - BSCEL COMMUNICATION DEVICE

*  'FINANC' - ICF FINANCE COMMUNICATION DEVICE

*  'INTRA ' - INTRA SYSTEMS COMMUNICATION

*  'LU1 ' - LU1 COMMUNICATION DEVICE

*  'RETAIL' - RETAIL COMMUNICATION DEVICE

*  'SNUF ' - SNA UPLINE FACILITY COMMUNICATION DEVICE

*  'NVT ' - NETWORK VIRTUAL TERMINAL (NVT)

   02 REQUESTOR-DEVICE       PIC X.

*  N - NOT A REQUESTOR DEVICE

*  Y - A REQUESTOR DEVICE

   02 ACQUIRE-STATUS         PIC X.

*  N - DEVICE NOT ACQUIRED

*  Y - DEVICE ACQUIRED

   02 INVITE-STATUS          PIC X.

*  N - DEVICE NOT INVITED

*  Y - DEVICE INVITED

   02 DATA-AVAILABLE-STATUS  PIC X.

*  N - NO DATA IS AVAILABLE

*  Y - INVITED DATA AVAILABLE

   02 DISPLAY-DIMENSIONS.

   03 NUMBER-OF-ROWS         PIC S9(4) COMP-4.

   03 NUMBER-OF-COLUMNS      PIC S9(4) COMP-4.

   02 DISPLAY-ALLOW-BLINK    PIC X.

*  N - NOT BLINK CAPABLE

*  Y - BLINK CAPABLE

   02 ONLINE-OFFLINE-STATUS  PIC X.

*  O - DISPLAY IS ONLINE

*  F - DISPLAY IS OFFLINE

   02 DISPLAY-LOCATION       PIC X.

*  L - LOCAL DISPLAY

*  R - REMOTE DISPLAY

   02 DISPLAY-TYPE           PIC X.

*  A - ALPHANUMERIC OR KATAKANA

*  I - IDEOGRAPHIC

*  G - GRAPHIC DBCS


```cobol

```cobol

```cobol
                                                                Appendixes 619
```

```

```

   02 KEYBOARD-TYPE                      PIC X.

*  A - ALPHANUMERIC OR KATAKANA KEYBOARD

*  I - IDEOGRAPHIC KEYBOARD

   02 CONVERSATION-STATUS                PIC X.

*  N - CONVERSATION NOT INITIATED

*  Y - CONVERSATION INITIATED

*  (VALID FOR ALL COMMUNICATION TYPES).

   02 SYNCHRONIZATION-LEVEL              PIC X.

*  0 - SYNCHRONIZATION LEVEL 0 (SYNLVL(*NONE))

*  1 - SYNCHRONIZATION LEVEL 1 (SYNLVL(*CONFIRM))

*  (APPC APPLICATIONS ONLY)

*  2 - SYNCHRONIZATION LEVEL 2 (SYNLVL(*COMMIT))

   02 CONVERSATION-USED                  PIC X.

*  M - MAPPED CONVERSATION

*  B - BASIC CONVERSATION

*  (APPC APPLICATIONS ONLY)

   02 REMOTE-LOCATION-NAME               PIC X(8).

*  (ALL COMMUNICATION TYPES)

   02 LOCAL-LU-NAME                      PIC X(8).

*  (APPC APPLICATIONS ONLY)

   02 LOCAL-NETWORK-ID                   PIC X(8).

*  (APPC APPLICATIONS ONLY)

   02 REMOTE-LU-NAME                     PIC X(8)

*  (APPC APPLICATIONS ONLY)

   02 REMOTE-NETWORK-ID                  PIC X(8).

*  (APPC APPLICATIONS ONLY)

   02 MODE                               PIC X(8).

*  (APPC APPLICATIONS ONLY)

   02 WORKSTATION-CONTROLLER             PIC X.

*  N - NOT ATTACHED

*  1 - ATTACHED TO CONTROLLER 1

*  2 - ATTACHED TO CONTROLLER 2

*  3 - ATTACHED TO CONTROLLER 3

   02 DISPLAY-IS-COLOR                   PIC X.

*  Y - YES

*  N - NO

   02 DISPLAY-ALLOWS-GRID-LINES PIC X.

*  N - NO

*  1 - YES

   02 LU6-CONVERSATION-STATE             PIC X.

*  '00'X - RESET

*  '01'X - SEND

*  '02'X - DEFER RECEIVED

*  '03'X - DEFER DEALLOCATE

*  '04'X - RECEIVE

*  '05'X - CONFIRM

*  '06'X - CONFIRM SEND

*  '07'X - CONFIRM DEALLOCATE

*  '08'X - COMMIT

*  '09'X - COMMIT SEND

*  '0A'X - COMMIT DEALLOCATE

*  '0B'X - DEALLOCATE

*  '0C'X - ROLLBACK REQUIRED

   02 LU6-CONVERSATION-CORRELATE PIC X(8).

   02 FILLER                             PIC X(31).

*  RESERVED

   02 CALLING-PARTY-ID.

   03 REMOTE-NUMBER-LENGTH               PIC S9(4) COMP-4.

   03 REMOTE-NUMBERING-TYPE              PIC X(2).

*             00 - UNKNOWN

*             01 - INTERNATIONAL

*             02 - NATIONAL

*             03 - NETWORK-SPECIFIC

*             04 - SUBSCRIBER

*             06 - ABBREVIATED

*             07 - RESERVED

   03 REMOTE-NUMBERING-PLAN              PIC X(2).

*             00 - UNKNOWN

*             01 - ISDN/TELEPHONY

*             03 - DATA

*             04 - TELEX

*             08 - NATIONAL STANDARD

*             09 - PRIVATE

*             15 - RESERVED

   03 REMOTE-NUMBER                      PIC X(40).

   03 FILLER                             PIC X(4).

*             RESERVED

   03 REMOTE-SUBADDR-LENGTH              PIC S9(4) COMP-4.

   03 REMOTE-SUBADDR-TYPE              PIC X(2).

*           00 - NSAP

*           02 - USER SPECIFIED

   03 REMOTE-SUBADDRESS                PIC X(40).

   03 FILLER                           PIC X.

*           RESERVED

   03 CALL-TYPE                        PIC X.

*           0 - CALL IN

*           1 - CALL OUT

*           2 - NON-ISDN

   03 REMOTE-NETADDR-LENGTH            PIC S9(4) COMP-4.

   03 REMOTE-NETADDRESS                PIC X(32).

   03 FILLER                           PIC X(4).

*           RESERVED

   03 REMOTE-ADDREXT-LENGTH            PIC S9(4) COMP-4.

   03 REMOTE-ADDREXT-TYPE              PIC X.

*           0 - ISO 8348/AD2

*           2 - NOT ISO 8348/AD2

   03 REMOTE-ADDRESS-EXTENSION PIC X(40).

   03 FILLER                           PIC X(4).

*           RESERVED

   03 X25-CALL-TYPE                    PIC X.

*           0 - INCOMING SVC

*           1 - OUTGOING SVC

*           2 - NOT X25 SVC

   02 TRANSACTION-PROGRAM-NAME         PIC X(64).

   02 LU6-PROTECTED-LUWID.

   03 LENGTH-OF-PROT-LUWID-FIELDS              PIC S9(4) COMP-4.

   03 FILLER REDEFINES LENGTH-OF-PROT-LUWID-FIELDS.


```cobol

```cobol

```cobol
            05 LENGTH-OF-PROT-LUWID-FIELD PIC X.

            05 LENGTH-OF-PROT-LU-NAME          PIC X.
```

```

```

   03 NETWORK-QUAL-PROT-LU-NAME                PIC X(17).

   03 PROTECTED-INST-SEQ-NUMBERS.


```cobol

```cobol

```cobol
            05 PROT-INSTANCE-NUMBER            PIC X(6).

            05 PROT-SEQUENCE-NUMBER            PIC S9(4) COMP-4.
```

```

```

   02 LU6-UNPROTECTED-LUWID.

   03 LENGTH-OF-UNPROT-LUWID-FIELDS            PIC S9(4) COMP-4.

   03 FILLER REDEFINES LENGTH-OF-UNPROT-LUWID-FIELDS.


```cobol

```cobol

```cobol
            05 LENGTH-OF-UNPROT-LUWID-FIELD PIC X.

            05 LENGTH-OF-UNPROT-LU-NAME        PIC X.
```

```

```

   03 NETWORK-QUAL-UNPROT-LU-NAME              PIC X(17).

   03 UNPROTECTED-INST-SEQ-NUMBERS.


```cobol

```cobol

```cobol
            05 UNPROT-INSTANCE-NUMBER          PIC X(6).

            05 UNPROT-SEQUENCE-NUMBER          PIC S9(4) COMP-4.
```

```

```

Appendix G. PROCESS Statement


```cobol

```cobol

```cobol
         The PROCESS statement is an optional part of the COBOL source program. It lets you specify options that
         you would normally spencify at compilation time.

         Options specified in the PROCESS statement override the corresponding options specified in the
         CRTCBLMOD or CRTBNDCBL CL command.

         The format of the PROCESS statement is as follows:

         PROCESS Statement - Format
```

```

```

   PROCESS  option-1


```cobol

```cobol

```cobol
                              .
```

```

```

Corresponding Create Command Options


```cobol

```cobol

```cobol
         The following tables indicate the allowable PROCESS statement options and the equivalent CRTCBLMOD
         and CRTBNDCBL command parameters and options. The defaults are underlined.

         Descriptions of the PROCESS statement options correspond to the parameter and option descriptions for
         the CRTCBLMOD and CRTBNDCBL parameters. See the IBM Rational Development Studio for i: ILE COBOL
         Programmer's Guide for more information.

                                                                  Appendixes 621
                        PROCESS Statement Options                  CRTCBLMOD/CRTBNDCBL
                                                                  OUTPUT Parameter Options
          OUTPUT
          NOOUTPUT                                 *PRINT
                                                   *NONE
                         PROCESS Statement Option
                                                                   CRTCBLMOD/CRTBNDCBL
          GENLVL(nn)                                               GENLVL Parameter Option
                                                   nn
                        PROCESS Statement Options
                                                                   CRTCBLMOD/CRTBNDCBL
          SOURCE                                                  OPTION Parameter Options
          SRC
          NOSOURCE                                 *SOURCE
          NOSRC                                    *SRC
                                                   *NOSOURCE
          NOXREF                                   *NOSRC
          XREF
                                                   *NOXREF
          GEN                                      *XREF
          NOGEN
                                                   *GEN
          NOSEQUENCE                               *NOGEN
          SEQUENCE
                                                   *NOSEQUENCE
          NOVBSUM                                  *SEQUENCE
          VBSUM
                                                   *NOVBSUM
          NONUMBER                                 *VBSUM
          NUMBER
          LINENUMBER                               *NONUMBER
                                                   *NUMBER
          NOMAP                                    *LINENUMBER
          MAP
                                                   *NOMAP
          NOOPTIONS                                *MAP
          OPTIONS
                                                   *NOOPTIONS
          QUOTE                                    *OPTIONS
          APOST
                                                   *QUOTE
          NOSECLVL                                 *APOST
          SECLVL
                                                   *NOSECLVL
          PRTCORR                                  *SECLVL
          NOPRTCORR
                                                   *PRTCORR
```

```

```

622 IBM i: ILE COBOL Language Reference            *NOPRTCORR

```cobol

```cobol

```cobol
              PROCESS Statement Options                  CRTCBLMOD/CRTBNDCBL
                                                        OPTION Parameter Options
```

```

```

MONOPRC
NOMONOPRC                                *MONOPRC

```cobol

```cobol

```cobol
                                         *NOMONOPRC
```

```

```

RANGE
NORANGE                                  *RANGE

```cobol

```cobol

```cobol
                                         *NORANGE
```

```

```

NOUNREF
UNREF                                    *NOUNREF

```cobol

```cobol

```cobol
                                         *UNREF
```

```

```

NOSYNC
SYNC                                     *NOSYNC

```cobol

```cobol

```cobol
                                         *SYNC
```

```

```

NOCRTF
CRTF                                     *NOCRTF

```cobol

```cobol

```cobol
                                         *CRTF
```

```

```

NODUPKEYCHK
DUPKEYCHK                                *NODUPKEYCHK

```cobol

```cobol

```cobol
                                         *DUPKEYCHK
```

```

```

NOINZDLT
INZDLT                                   *NOINZDLT

```cobol

```cobol

```cobol
                                         *INZDLT
```

```

```

NOBLK
BLK                                      *NOBLK

```cobol

```cobol

```cobol
                                         *BLK
```

```

```

STDINZ
NOSTDINZ                                 *STDINZ
STDINZHEX00                              *NOSTDINZ

```cobol

```cobol

```cobol
                                         *STDINZHEX00
```

```

```

NODDSFILLER
DDSFILLER                                *NODDSFILLER
Not applicable                           *DDSFILLER

STDTRUNC                                 *NOIMBEDERR
NOSTDTRUNC                               *IMBEDERR

CHGPOSSGN                                *STDTRUNC
NOCHGPOSSGN                              *NOSTDTRUNC
Not applicable

```cobol

```cobol

```cobol
                                         *CHGPOSSGN
```

```

```

MONOPIC                                  *NOCHGPOSSGN
NOMONOPIC

```cobol

```cobol

```cobol
                                         *NOEVENTF
                                         *EVENTF

                                         *MONOPIC
                                         *NOMONOPIC

                                         Appendixes 623
              PROCESS Statement Options                  CRTCBLMOD/CRTBNDCBL
                                                        OPTION Parameter Options
```

```

```

NOCRTARKIDX
CRTARKIDX                                *NOCRTARKIDX

```cobol

```cobol

```cobol
                                         *CRTARKIDX
              PROCESS Statement Options
                                                         CRTCBLMOD/CRTBNDCBL
```

```

```

NOVARCHAR                                               CVTOPT Parameter Options
VARCHAR

```cobol

```cobol

```cobol
                                         *NOVARCHAR
```

```

```

NODATETIME                               *VARCHAR
DATETIME

```cobol

```cobol

```cobol
                                         *NODATETIME
```

```

```

NOCVTPICXGRAPHIC                         *DATETIME
CVTPICXGRAPHIC
CVTPICGGRAPHIC                           *NOPICXGRAPHIC
NOCVTPICGGRAPHIC                         *PICXGRAPHIC

```cobol

```cobol

```cobol
                                         *PICGGRAPHIC
```

```

```

NOCVTPICNGRAPHIC                         *NOPICGGRAPHIC
CVTPICNGRAPHIC

```cobol

```cobol

```cobol
                                         *NOPICNGRAPHIC
```

```

```

NOFLOAT                                  *PICNGRAPHIC
FLOAT

```cobol

```cobol

```cobol
                                         *NOFLOAT
```

```

```

NODATE                                   *FLOAT
DATE

```cobol

```cobol

```cobol
                                         *NODATE
```

```

```

NOTIME                                   *DATE
TIME

```cobol

```cobol

```cobol
                                         *NOTIME
```

```

```

NOTIMESTAMP                              *TIME
TIMESTAMP

```cobol

```cobol

```cobol
                                         *NOTIMESTAMP
```

```

```

NOCVTTODATE                              *TIMESTAMP
CVTTODATE

```cobol

```cobol

```cobol
                                         *NOCVTTODATE
              PROCESS Statement Options  *CVTTODATE
```

```

```

NOOPTIMIZE                                               CRTCBLMOD/CRTBNDCBL
BASICOPT                                              OPTIMIZE Parameter Options
FULLOPT
NEVEROPTIMIZE                            *NONE

```cobol

```cobol

```cobol
                                         *BASIC
                                         *FULL
                                         *NEVER

              PROCESS Statement Options                     CRTCBLMOD/CRTBNDCBL
```

```

```

NOFIPS                                                    FLAGSTD Parameter Options
MINIMUM
INTERMEDIATE                                *NOFIPS
HIGH                                        *MINIMUM

```cobol

```cobol

```cobol
                                            *INTERMEDIATE
```

```

```

NOOBSOLETE                                  *HIGH
OBSOLETE

```cobol

```cobol

```cobol
                                            *NOOBSOLETE
                                            *OBSOLETE
```

```

```

PROCESS Statement Options EXTDSPOPT(a b c)            CRTCBLMOD/CRTBNDCBL

```cobol

```cobol

```cobol
                                                  EXTDSPOPT Parameter Options
```

```

```

DFRWRT                                      *DFRWRT
NODFRWRT                                    *NODFRWRT

UNDSPCHR                                    *UNDSPCHR
NOUNDSPCHR                                  *NOUNDSPCHR

ACCUPDALL                                   *ACCUPDALL
ACCUPDNE                                    *ACCUPDNE


```cobol

```cobol

```cobol
               PROCESS Statement Option            CRTCBLMOD/CRTBNDCBL
                                                    FLAG Parameter Option
```

```

```

FLAG(nn)                                                            nn

```cobol

```cobol

```cobol
              PROCESS Statement Options
                                                   CRTCBLMOD/CRTBNDCBL
```

```

```

LINKPGM                                           LINKLIT Parameter Options
LINKPRC

```cobol

```cobol

```cobol
                                            *PGM
                                            *PRC

      PROCESS Statement Options SRTSEQ(a)                   CRTCBLMOD/CRTBNDCBL
```

```

```

HEX                                                        SRTSEQ Parameter Options
JOB
JOBRUN                                      *HEX
LANGIDUNQ                                   *JOB
LANGIDSHR                                   *JOBRUN
"LIBL/sort-seq-table-name"                  *LANGIDUNQ
"CURLIB/sort-seq-table-name"                *LANGIDSHR
"library-name/sort-seq-table-name"          *LIBL/sort-seq-table-name
"sort-seq-table-name"                       *CURLIB/sort-seq-table-name

```cobol

```cobol

```cobol
                                            library-name/sort-seq-table-name
                                            sort-seq-table-name

                                                         Appendixes 625
      PROCESS Statement Options LANGID(a)                     CRTCBLMOD/CRTBNDCBL
```

```

```

JOBRUN                                                       LANGID Parameter Options
JOB
"language-identifier-name"                    *JOBRUN

```cobol

```cobol

```cobol
                                              *JOB
                                              language-identifier-name
```

```

```

   PROCESS Statement Options ENBPFRCOL(a)                     CRTCBLMOD/CRTBNDCBL

PEP                                                       ENBPFRCOL Parameter Options
ENTRYEXIT
FULL                                          *PEP

```cobol

```cobol

```cobol
                                              *ENTRYEXIT
                                              *FULL

      PROCESS Statement Options PRFDTA(a)                     CRTCBLMOD/CRTBNDCBL
                                                             PRFDTA Parameter Options
```

```

```

NOCOL
COL                                           *NOCOL

```cobol

```cobol

```cobol
                                              *COL
```

```

```

   PROCESS Statement Options CCSID(a b c d)                   CRTCBLMOD/CRTBNDCBL

```cobol

```cobol

```cobol
                                                              CCSID Parameter Options
```

```

```

a = Locale single-byte data CCSID

```cobol

```cobol

```cobol
                                              *JOBRUN
```

```

```

JOBRUN                                        *JOB
JOB                                           *HEX
HEX                                           coded-character-set-identifier
coded-character-set-identifier

```cobol

```cobol

```cobol
                                              Not applicable
```

```

```

b = Non-locale single-byte data CCSID

```cobol

```cobol

```cobol
                                              Not applicable
```

```

```

CCSID
(uses CCSID specified for "a" above)
JOBRUN
JOB
HEX
coded-character-set-identifier

c = Non-locale double-byte data CCSID

CCSID
(uses CCSID specified for "a" above)
JOBRUN
JOB
HEX
coded-character-set-identifier

d = XML GENERATE single-byte or unicode data
output CCSID

   PROCESS Statement Options CCSID(a b c d)                  CRTCBLMOD/CRTBNDCBL

```cobol

```cobol

```cobol
                                                             CCSID Parameter Options
```

```

```

JOBRUN                                       Not applicable
CCSID
(uses CCSID specified for "a" above)
JOB
HEX
coded-character-set-identifier


```cobol

```cobol

```cobol
     PROCESS Statement Option NTLCCSID(a)                    CRTCBLMOD/CRTBNDCBL
                                                          NTLCCSID Parameter Options
```

```

```

13488
coded-character-set-identifier               13488

```cobol

```cobol

```cobol
                                             coded-character-set-identifier

     PROCESS Statement Options DATTIM(a b)                   CRTCBLMOD/CRTBNDCBL
                                             Not applicable
```

```

```

4-digit base century (default 1900)
2-digit base year (default 40)


```cobol

```cobol

```cobol
     PROCESS Statement Options THREAD(a)                     CRTCBLMOD/CRTBNDCBL
                                             Not applicable
```

```

```

NOTHREAD
SERIALIZE

PROCESS Statement Options ARITHMETIC(a)          CRTCBLMOD/CRTBNDCBL

```cobol

```cobol

```cobol
                                             ARITHMETIC Parameter Options
```

```

```

NOEXTEND                                     *NOEXTEND
EXTEND31                                     *EXTEND31
EXTEND31FULL                                 *EXTEND31FULL
EXTEND63                                     *EXTEND63


```cobol

```cobol

```cobol
               PROCESS Statement Option                      CRTCBLMOD/CRTBNDCBL
                                             Not applicable
```

```

```

NOGRAPHIC
GRAPHIC


```cobol

```cobol

```cobol
               PROCESS Statement Option                      CRTCBLMOD/CRTBNDCBL
                                             Not applicable
```

```

```

NONATIONAL
NATIONAL
NATIONALPICNLIT


```cobol

```cobol

```cobol
               PROCESS Statement Option                      CRTCBLMOD/CRTBNDCBL
                                             Not applicable
```

```

```

NOLSPTRALIGN
LSPTRALIGN


```cobol

```cobol

```cobol
                                                            Appendixes 627
               PROCESS Statement Option                                CRTCBLMOD/CRTBNDCBL
                                                       Not applicable
```

```

```

NOCOMPASBIN
COMPASBIN


```cobol

```cobol

```cobol
               PROCESS Statement Option                                CRTCBLMOD/CRTBNDCBL
                                                                    DBGVIEW Parameter Options
```

```

```

NOCOMPRESSDBG
COMPRESSDBG                                            *NOCOMPRESSDBG

```cobol

```cobol

```cobol
                                                       *COMPRESSDBG

     PROCESS Statement Option OPTVALUE(a)                              CRTCBLMOD/CRTBNDCBL
                                                       Not applicable
```

```

```

NOOPT
OPT


```cobol

```cobol

```cobol
               PROCESS Statement Option                                CRTCBLMOD/CRTBNDCBL
                                                       Not applicable
```

```

```

NOADJFILLER
ADJFILLER

PROCESS Statement Option NTLPADCHAR(a b c)                     CRTCBLMOD/CRTBNDCBL
a = padding character for moving single-byte to national  NTLPADCHAR Parameter Options

NX"0020"                                               NX"0020"
a national hexadecimal literal                         a national character
representing one national character

b = padding character for moving double-byte to national

NX"3000"                                               NX"3000"
a national hexadecimal literal                         a national character
representing one national character

c = padding character for moving national to national

NX"3000"                                               NX"3000"
a national hexadecimal literal                         a national character
representing one national character


```cobol

```cobol

```cobol
       PROCESS Statement Option LICOPT(a)                              CRTCBLMOD/CRTBNDCBL
```

```

```

licensed-internal-code-option-string                                   LICOPT Parameter Option

```cobol

```cobol

```cobol
                                                       licensed-internal-code-option-string
```

```

```

   PROCESS Statement Option PGMINFO(a b c)                  CRTCBLMOD/CRTBNDCBL
a = program interface information to be generated         PGMINFO Parameter Options

PROCESS Statement Option PGMINFO(a b c)                        CRTCBLMOD/CRTBNDCBL

```cobol

```cobol

```cobol
                                                             PGMINFO Parameter Options
```

```

```

NOPGMINFO                                           *NO
PCML                                                *PCML

b = location for the generated program information

MODULE                                              *STMF

```cobol

```cobol

```cobol
                                                    *MODULE
                                                    *ALL
```

```

```

c = mono-case or mixed case identifiers

MONOCASE
NOMONOCASE


```cobol

```cobol

```cobol
      PROCESS Statement Options STGMDL(a)                                    CRTCBLMOD
```

```

```

INHERIT                                                            STGMDL Parameter Options
SNGLVL
TERASPACE                                           *INHERIT

```cobol

```cobol

```cobol
                                                    *SNGLVL
                                                    *TERASPACE

      PROCESS Statement Options STGMDL(a)                                     CRTBNDCBL
```

```

```

SNGLVL                                                             STGMDL Parameter Options
INHERIT
TERASPACE                                           *SNGLVL

```cobol

```cobol

```cobol
                                                    *INHERIT
                                                    *TERASPACE

      PROCESS Statement Options ACTGRP(a)                                     CRTBNDCBL
```

```

```

STGMDL                                                             ACTGRP Parameter Options
NEW
CALLER                                              *STGMDL
'activation-group-name'                             *NEW

```cobol

```cobol

```cobol
                                                    *CALLER
                                                    activation-group-name
```

```

```

Appendix H. Complex OCCURS DEPENDING ON


```cobol

```cobol

```cobol
         Complex OCCURS DEPENDING ON (ODO) is supported as an extension to the COBOL 85 Standard.

         The basic forms of complex ODO permitted by the compiler are as follows:

          Variably located item or group: A data item described by an OCCURS clause with the DEPENDING ON
           option is followed by a nonsubordinate data item or group.

          Variably located table: A data item described by an OCCURS clause with the DEPENDING ON option is
           followed by a nonsubordinate data item described by an OCCURS clause.

          Table with variable-length elements: A data item described by an OCCURS clause contains a
           subordinate data item described by an OCCURS clause with the DEPENDING ON option.

                                                             Appendixes 629
```

```

```

 Index name for a table with variable-length elements.
 Element of a table with variable-length elements.

Complex ODO can help you save disk space, but it can be tricky to use and can make maintaining your
code more difficult.

The following example illustrates the possible types of occurrence of complex ODO:

01 FIELD-A.                                                PIC S99.

```cobol

```cobol

```cobol
       02 COUNTER-1                                        PIC S99.
       02 COUNTER-2
       02 TABLE-1.                                         PIC X(3).
            03 RECORD-1 OCCURS 1 TO 5 TIMES                PIC X(5). 1
                                  DEPENDING ON COUNTER-1
       02 EMPLOYEE-NUMBER                                                      2 3
       02 TABLE-2 OCCURS 5 TIMES                                               4
                           INDEXED BY INDX.                PIC 99. 5
            03 TABLE-ITEM
            03 RECORD-2 OCCURS 1 TO 3 TIMES                PIC S99.
                                  DEPENDING ON COUNTER-2.
                  04 DATA-NUM
```

```

```

In the example, COUNTER-1 is called an ODO object because it is the object of the DEPENDING ON
clause of RECORD-1. RECORD-1 is called an ODO subject. Similarly, COUNTER-2 is the ODO object of the
corresponding ODO subject, RECORD-2.

The types of complex ODO occurrences shown in the example above are as follows:

1

```cobol

```cobol

```cobol
     A variably located item: EMPLOYEE-NUMBER is a data item following, but not subordinate to, a
     variable-length table in the same level-01 record.
```

```

```

2

```cobol

```cobol

```cobol
     A variably located table: TABLE-2 is a table following, but not subordinate to, a variable-length table in
     the same level-01 record.
```

```

```

3

```cobol

```cobol

```cobol
     A table with variable-length elements: TABLE-2 is a table containing a subordinate data item,
     RECORD-2, whose number of occurrences varies depending on the content of its ODO object.
```

```

```

4

```cobol

```cobol

```cobol
     An index name, INDX, for a table with variable-length elements.
```

```

```

5

```cobol

```cobol

```cobol
     An element, TABLE-ITEM, of a table with variable-length elements.
```

```

```

The length of the variable portion of each record is the product of its ODO object and the length of its ODO
subject. For example, whenever a reference is made to one of the complex ODO items shown above, the
actual length, if used, is computed as follows:

 The length of TABLE-1 is calculated by multiplying the contents of COUNTER-1 (the number of
  occurrences of RECORD-1) by 3 (the length of RECORD-1).

 The length of TABLE-2 is calculated by multiplying the contents of COUNTER-2 (the number of
  occurrences of RECORD-2) by 2 (the length of RECORD-2), and adding the length of TABLE-ITEM.

 The length of FIELD-A is calculated by adding the lengths of COUNTER-1, COUNTER-2, TABLE-1,
  EMPLOYEE-NUMBER, and TABLE-2 times 5.

You must set every ODO object in a group before you reference any complex ODO item in the group.
For example, before you refer to EMPLOYEE-NUMBER in the code above, you must set COUNTER-1 and
COUNTER-2 even though EMPLOYEE-NUMBER does not directly depend on either ODO object for its
value.

Effects of a Change in ODO Value


```cobol

```cobol

```cobol
         If a data item described by an OCCURS clause with the DEPENDING ON option is followed in the same
         group by one or more nonsubordinate data items (a form of complex ODO), any change in value of the
         ODO object affects subsequent references to complex ODO items in the record:
```

```

```

 The size of any group containing the relevant ODO clause reflects the new value of the ODO object.

 A MOVE to a group containing the ODO subject is made based on the new value of the ODO object.

 The location of any nonsubordinate items following the item described with the ODO clause is affected
  by the new value of the ODO object. (To preserve the contents of the nonsubordinate items, move them
  to a work area before the value of the ODO object changes; then move them back.)

The value of an ODO object can change when you move data to the ODO object or to the group in which
it is contained. The value can also change if the ODO object is contained in a record that is the target of a
READ statement.

Preventing Errors when Changing the ODO Object Value


```cobol

```cobol

```cobol
         Be careful if you reference a complex-ODO index name (an index name for a table with variable-length
         elements) after having changed the value of the ODO object for a subordinate data item in the table. When
         you change the value of an ODO object, the byte offset in an associated complex-ODO index is no longer
         valid because the table length has changed. Unless you take precautions, you will obtain unexpected
         results if you then code a reference to the index name such as in the following:

          A reference to an element of the table

          A SET statement of the form SET integer-data-item TO index-name (format-1)

          A SET statement of the form SET index-name UP|DOWN BY integer (format-2)

         To avoid this type of error, do the following:

         1. Save the index item in an integer data item. (Doing so causes an implicit conversion: the integer item
             receives the table element occurrence number corresponding to the offset in the index.)

         2. Change the value of the ODO object.

         3. Immediately restore the index item from the integer data item. (Doing so causes an implicit
             conversion: the index item receives the offset corresponding to the table element occurrence number
             in the integer item. The offset is computed according to the table length then in effect.)

         The following code shows how to save and restore the index name shown in "Appendix H. Complex
         OCCURS DEPENDING ON" on page 629 when the ODO object COUNTER-2 changes.
```

```

```

 77   INTEGER-DATA-ITEM-1  PIC 99.
 ...

```cobol

```cobol

```cobol
      SET INDX TO 5.
```

```

```

*              INDX is valid at this point.

*     SET INTEGER-DATA-ITEM-1 TO INDX.
*              INTEGER-DATA-ITEM-1 now has the

```cobol

```cobol

```cobol
               occurrence number corresponding to INDX.
```

```

```

*

```cobol

```cobol

```cobol
      MOVE NEW-VALUE TO COUNTER-2.
```

```

```

*              INDX is not valid at this point.
*
*     SET INDX TO INTEGER-DATA-ITEM-1.

```cobol

```cobol

```cobol
               INDX is now valid, containing the offset
               corresponding to INTEGER-DATA-ITEM-1, and
               can be used with the expected results.
```

```

```

Preventing Overlay When Adding Elements to a Variable Table


```cobol

```cobol

```cobol
         Be careful if you increase the number of elements in a variable-occurrence table that is followed by one
         or more nonsubordinate data items in the same group. When you increment the value of the ODO object
         and add an element to a table, you can inadvertently overlay the variably located data items that follow
         the table.

         To avoid this type of error, do the following:

         1. Save the variably located data items that follow the table in another data area.
         2. Increment the value of the ODO object.
         3. Move data into the new table element (if needed).
         4. Restore the variably located data items from the data area where you saved them.

                                                          Appendixes 631
```

```

```

In the following example, suppose you want to add an element to the table VARY-FIELD-1, whose number
of elements depends on the ODO object CONTROL-1. VARY-FIELD-1 is followed by the nonsubordinate
variably located data item GROUP-ITEM-1, whose elements could potentially be overlaid.

WORKING-STORAGE SECTION.                         PIC X(10).
01 VARIABLE-REC.                                 PIC S99.

```cobol

```cobol

```cobol
                                                 PIC S99.
       05 FIELD-1                                PIC X(5).
       05 CONTROL-1
       05 CONTROL-2                              PIC X(9).
       05 VARY-FIELD-1 OCCURS 1 TO 10 TIMES
                                                 PIC X(9).
                  DEPENDING ON CONTROL-1
       05 GROUP-ITEM-1.

              10 VARY-FIELD-2
                         OCCURS 1 TO 10 TIMES
                         DEPENDING ON CONTROL-2
```

```

```

01 STORE-VARY-FIELD-2.

```cobol

```cobol

```cobol
       05 GROUP-ITEM-2.
              10 VARY-FLD-2
                         OCCURS 1 TO 10 TIMES
                         DEPENDING ON CONTROL-2
```

```

```

Each element of VARY-FIELD-1 has 5 bytes, and each element of VARY-FIELD-2 has 9 bytes. If
CONTROL-1 and CONTROL-2 both contain the value 3, you can picture storage for VARY-FIELD-1 and
VARY-FIELD-2 as follows:

VARY-FIELD-
1(1)
VARY-FIELD-
1(2)
VARY-FIELD-
1(3)

To add a fourth element to VARY-FIELD-1, code as follows to prevent overlaying the first 5 bytes of
VARY-FIELD-2. (GROUP-ITEM-2 serves as temporary storage for the variably located GROUP-ITEM-1.)

MOVE GROUP-ITEM-1 TO GROUP-ITEM-2.
ADD 1 TO CONTROL-1.
MOVE five-byte-field TO

   VARY-FIELD-1 (CONTROL-1).
MOVE GROUP-ITEM-2 TO GROUP-ITEM-1.

You can picture the updated storage for VARY-FIELD-1 and VARY-FIELD-2 as follows:

VARY-FIELD-
1(1)
VARY-FIELD-
1(2)
VARY-FIELD-
1(3)
VARY-FIELD-
1(4)

Note that the fourth element of VARY-FIELD-1 did not overlay the first element of VARY-FIELD-2.

Appendix I. ACCEPT/DISPLAY and COBOL/2 Considerations


```cobol

```cobol

```cobol
         The ILE COBOL extended ACCEPT and DISPLAY statements are similar to the IBM COBOL/2TM ACCEPT and
         DISPLAY statements (Format 2) with the following exceptions:

          Some WITH phrases are only syntax checked (as shown in the extended ACCEPT and DISPLAY syntax
           diagrams).

          ON ESCAPE is not used as an alternative to ON EXCEPTION.
```

```

```

 If phrases are duplicated in a displayed or an accepted data item, the ILE COBOL compiler issues a
  severe error message. The COBOL/2 compiler permits some duplication of phrases, such as UPON and
  BELL.

 AUTO-SKIP may be specified with a group item on a ILE COBOL extended ACCEPT statement but the
  COBOL/2 compiler generates a severe error message.

 BELL may be specified with a group item on a ILE COBOL extended ACCEPT statement but the COBOL/2
  compiler generates a severe error message.

 The ILE COBOL compiler accepts and applies the following to the appropriate fields if they are specified
  with a group item. The COBOL/2 compiler generates a severe error message.
  - REQUIRED
  - SECURE
  - LEFT-JUSTIFY
  - RIGHT-JUSTIFY
  - SPACE-FILL
  - TRAILING-SIGN
  - UPDATE
  - ZERO-FILL

 The COBOL/2 compiler justifies the signed numeric data (displayed and accepted) to the left, and the
  ILE COBOL compiler justifies these data items to the right.

 The COBOL/2 compiler handles special effects with figurative constants when found in the DISPLAY
  statement (for example, DISPLAY SPACE will do the same as DISPLAY WITH BLANK SCREEN), while the
  ILE COBOL compiler does not apply any special effects to the figurative constants when found as data
  items to be displayed in the extended DISPLAY statement.

 The COBOL/2 compiler uses all of the screen positions for displayable data items, while the ILE COBOL
  compiler always needs one byte preceding each displayable data item for the attribute byte. For this
  reason, line 1 and column 1 cannot be used on the ILE COBOL extended ACCEPT or DISPLAY statement.
  (Error message LNC1263 is issued at compilation time, and LNR7054 at run time.)

 When one ACCEPT or DISPLAY statement contains the UNDERLINE, HIGHLIGHT and REVERSE-VIDEO
  phrases in one WITH phrase, the HIGHLIGHT phrase is ignored. A warning message (LNC0265) is
  generated at compile time if this combination is coded. In an extended DISPLAY statement, the UPON
  CRT-UNDER phrase is equivalent to the UNDERLINE phrase. To protect a field from being displayed on
  the screen, use the SECURE option.

 Unless you specify the EXTDSPOPT(*NODFRWRT) parameter in the CRTCBLMOD or CRTBNDCBL
  command, the ILE COBOL compiler buffers all extended DISPLAY statements until the next ACCEPT
  statement is encountered.

 Under the *NOUNDSPCHR compiler option, values below hexadecimal 20 cause undesirable results in
  extended ACCEPT and extended DISPLAY operations. To overcome this hardware limitation, use the
  (default) *UNDSPCHR option.

 The ILE COBOL compiler does not provide run-time configuration options.
 The length of the data-name in the CRT STATUS clause on the COBOL/2 compiler is 3 bytes, and the

  length on the ILE COBOL compiler is 6 bytes.


```cobol

```cobol

```cobol
                                                                                                                        Appendixes 633
```

```

```

Bibliography

For additional information about topics related to ILE COBOL programming on the IBM i system, refer to
the following IBM i publications:

 Communications Management, SC41-5406-02, provides information about using the Application
  Development ToolSet programming development manager (PDM) to work with lists of libraries, objects,
  members, and user-defined options to easily do such operations as copy, delete, and rename. Contains
  activities and reference material to help the user learn PDM. The most commonly used operations and
  function keys are explained in detail using examples.

 ADTS for AS/400: Source Entry Utility, SC09-2605-00, provides information about using the Application
  Development ToolSet source entry utility (SEU) to create and edit source members. The manual
  explains how to start and end an SEU session and how to use the many features of this full-screen
  text editor. The manual contains examples to help both new and experienced users accomplish various
  editing tasks, from the simplest line commands to using pre-defined prompts for high-level languages
  and data formats.

 Application Display Programming, SC41-5715-02, provides information about:

  - Using DDS to create and maintain displays for applications;

  - Creating and working with display files on the system;

  - Creating online help information;

  - Using UIM to define panels and dialogs for an application;

  - Using panel groups, records, or documents

 Recovering your system, SC41-5304-10, provides information about setting up and managing the
  following:

  - Journaling, access path protection, and commitment control

  - User auxiliary storage pools (ASPs)

  - Disk protection (device parity, mirrored, and checksum)

  Provides performance information about backup media and save/restore operations. Also includes
  advanced backup and recovery topics, such as using save-while-active support, saving and restoring to
  a different release, and programming tips and techniques.

 CICS for iSeries Application Programming Guide, SC41-5454-02, provides information on application
  programming for CICS® for IBM i. It includes guidance and reference information on the CICS
  application programming interface and system programming interface commands, and gives general
  information about developing new applications and migrating existing applications from other CICS
  platforms.

 CL Programming, SC41-5721-06, provides a wide-ranging discussion of IBM i programming topics
  including a general discussion on objects and libraries, CL programming, controlling flow and
  communicating between programs, working with objects in CL programs, and creating CL programs.
  Other topics include predefined and impromptu messages and message handling, defining and creating
  user-defined commands and menus, application testing, including debug mode, breakpoints, traces,
  and display functions.

 Communications Management, SC41-5406-02, provides information about work management in
  a communications environment, communications status, tracing and diagnosing communications
  problems, error handling and recovery, performance, and specific line speed and subsystem storage
  information.

 Experience RPG IV Tutorial, GK2T-9882-00, is an interactive self-study program explaining the
  differences between RPG III and RPG IV and how to work within the new ILE environment. An
  accompanying workbook provides additional exercises and doubles as a reference upon completion
  of the tutorial. ILE RPG code examples are shipped with the tutorial and run directly on the system.

 Copyright IBM Corp. 1993, 2019  635

```cobol

```cobol

```cobol
          GDDM Programming Guide, SC41-0536-00, provides information about using IBM i graphical data
           display manager (GDDM) to write graphics application programs. Includes many example programs
           and information to help users understand how the product fits into data processing systems.

          GDDM Reference, SC41-3718-00, provides information about using IBM i graphical data display
           manager (GDDM) to write graphics application programs. This manual provides detailed descriptions of
           all graphics routines available in GDDM. Also provides information about high-level language interfaces
           to GDDM.

          ICF Programming, SC41-5442-00, provides information needed to write application programs that use
           IBM i communications and the IBM i intersystem communications function (IBM i-ICF). Also contains
           information on data description specifications (DDS) keywords, system-supplied formats, return codes,
           file transfer support, and program examples.

          IDDU Use, SC41-5704-00, describes how to use the IBM i interactive data definition utility (IDDU) to
           describe data dictionaries, files, and records to the system. Includes:

           - An introduction to computer file and data definition concepts

           - An introduction to the use of IDDU to describe the data used in queries and documents

           - Representative tasks related to creating, maintaining, and using data dictionaries, files, record
               formats, and fields

           - Advanced information about using IDDU to work with files created on other systems and information
               about error recovery and problem prevention.

          IBM Rational Development Studio for i: ILE C/C++ Programmer's Guide, SC09-2712-07, provides
           information on how to develop applications using the ILE C language. It includes information
           about creating, running and debugging programs. It also includes programming considerations
           for interlanguage program and procedure calls, locales, handling exceptions, database, externally
           described and device files. Some performance tips are also described. An appendix includes
           information on migrating source code from EPM C/400 or System C/400 to ILE C.

          IBM Rational Development Studio for i: ILE C/C++ Language Reference, SC09-7852-02, describes the
           syntax, semantics, and IBM implementation of the C and C++ programming languages.

          IBM Rational Development Studio for i: ILE COBOL Programmer's Guide, SC09-2540-07, provides
           information about how to write, compile, bind, run, debug, and maintain ILE COBOL programs on the
           IBM i system. It provides programming information on how to call other ILE COBOL and non-ILE COBOL
           programs, share data with other programs, use pointers, and handle exceptions. It also describes how
           to perform input/output operations on externally attached devices, database files, display files, and ICF
           files.

          ILE Concepts, SC41-5606-09, explains concepts and terminology pertaining to the Integrated Language
           Environment (ILE) architecture of the IBM i licensed program. Topics covered include creating modules,
           binding, running programs, debugging programs, and handling exceptions.

          IBM Rational Development Studio for i: ILE RPG Programmer's Guide, SC09-2507-08, provides
           information about the ILE RPG programming language, which is an implementation of the RPG IV
           language in the Integrated Language Environment (ILE) on the IBM i system. It includes information on
           creating and running programs, with considerations for procedure calls and interlanguage programming.
           The guide also covers debugging and exception handling and explains how to use IBM i files and
           devices in RPG programs. Appendixes include information on migration to RPG IV and sample compiler
           listings. It is intended for people with a basic understanding of data processing concepts and of the RPG
           language.

          IBM Rational Development Studio for i: ILE RPG Reference, SC09-2508-08, provides information about
           the ILE RPG programming language. This manual describes, position by position and keyword by
           keyword, the valid entries for all RPG IV specifications, and provides a detailed description of all the
           operation codes and built-in functions. This manual also contains information on the RPG logic cycle,
           arrays and tables, editing functions, and indicators.

          Local Device Configuration, SC41-5121-00, provides information about configuring local devices on the
           IBM i system. This includes information on how to configure the following:

           - Local work station controllers (including twinaxial controllers)
```

```

```

  - Tape controllers
  - Locally attached devices (including twinaxial devices)
 Printer Device Programming, SC41-5713-06, provides information to help you understand and control
  printing. Provides specific information on printing elements and concepts of the IBM i system, printer
  file and print spooling support for printing operations, and printer connectivity. Includes considerations
  for using personal computers, other printing functions such as Business Graphics Utility (BGU),
  advanced function printing (AFP,,), and examples of working with the IBM i system printing elements
  such as how to move spooled output files from one output queue to a different output queue. Also
  includes an appendix of control language (CL) commands used to manage printing workload. Fonts
  available for use with the IBM i system are also provided. Font substitution tables provide a cross-
  reference of substituted fonts if attached printers do not support application-specified fonts.
 ADTS for AS/400: Screen Design Aid, SC09-2604-00, provides information about using the Application
  Development ToolSet screen design aid (SDA) to design, create, and maintain displays, menus, and
  online help information. The manual contains examples and information to help learn how to use SDA
  on the IBM i system and in the System/38 environment of the IBM i system.
 Security reference, SC41-5302-11, tells how system security support can be used to protect the system
  and the data from being used by people who do not have the proper authorization, protect the data
  from intentional or unintentional damage or destruction, keep security information up-to-date, and set
  up security on the system.
 Installing, upgrading, or deleting IBM i and related software, SC41-5120-11, provides step-by-step
  procedures for initial installation, installing licensed programs, program temporary fixes (PTFs), and
  secondary languages from IBM. This manual is also for users who already have an IBM i system with an
  installed release and want to install a new release.
For information about Systems Application Architecture (SAA) Common Programming Interface (CPI)
COBOL, refer to the following publication:
 Systems Application Architecture Common Programming Interface COBOL Reference, SC26-4354.


```cobol

```cobol

```cobol
                                                                                                                       Bibliography 637
```

```

```

Acknowledgments


```cobol

```cobol

```cobol
         IBM acknowledges the use of the following research product in the ILE COBOL compiler:
         S/SL

              Copyright 1981 by the University of Toronto
```

```

```

 Copyright IBM Corp. 1993, 2019                                                                639

Notices


```cobol

```cobol

```cobol
         This information was developed for products and services offered in the U.S.A.

         IBM may not offer the products, services, or features discussed in this document in other countries.
         Consult your local IBM representative for information on the products and services currently available in
         your area. Any reference to an IBM product, program, or service is not intended to state or imply that
         only that IBM product, program, or service may be used. Any functionally equivalent product, program, or
         service that does not infringe any IBM intellectual property right may be used instead. However, it is the
         user's responsibility to evaluate and verify the operation of any non-IBM product, program, or service.

         IBM may have patents or pending patent applications covering subject matter described in this
         document. The furnishing of this document does not grant you any license to these patents. You can
         send license inquiries, in writing, to:

         IBM Director of Licensing
         IBM Corporation
         North Castle Drive
         Armonk, NY 10504-1785
         U.S.A.

         For license inquiries regarding double-byte (DBCS) information, contact the IBM Intellectual Property
         Department in your country or send inquiries, in writing, to:

         Intellectual Property Licensing
         Legal and Intellectual Property Law
         IBM Japan Ltd.
         1623-14, Shimotsuruma, Yamato-shi
         Kanagawa 242-8502 Japan

         The following paragraph does not apply to the United Kingdom or any other country where such
         provisions are inconsistent with local law: INTERNATIONAL BUSINESS MACHINES CORPORATION
         PROVIDES THIS PUBLICATION "AS IS" WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESS OR
         IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF NON-INFRINGEMENT,
         MERCHANTABILITY OR FITNESS FOR A PARTICULAR PURPOSE. Some states do not allow disclaimer of
         express or implied warranties in certain transactions, therefore, this statement may not apply to you.

         This information could include technical inaccuracies or typographical errors. Changes are periodically
         made to the information herein; these changes will be incorporated in new editions of the publication.
         IBM may make improvements and/or changes in the product(s) and/or the program(s) described in this
         publication at any time without notice.

         Any references in this information to non-IBM Web sites are provided for convenience only and do not in
         any manner serve as an endorsement of those Web sites. The materials at those Web sites are not part of
         the materials for this IBM product and use of those Web sites is at your own risk.

         IBM may use or distribute any of the information you supply in any way it believes appropriate without
         incurring any obligation to you.

         Licensees of this program who wish to have information about it for the purpose of enabling: (i) the
         exchange of information between independently created programs and other programs (including this
         one) and (ii) the mutual use of the information which has been exchanged, should contact:

         IBM Corporation
         Software Interoperability Coordinator, Department YBWA
         3605 Highway 52 N
         Rochester, MN 55901
         U.S.A.
```

```

```

 Copyright IBM Corp. 1993, 2019  641

```cobol

```cobol

```cobol
         Such information may be available, subject to appropriate terms and conditions, including in some cases,
         payment of a fee.

         The licensed program described in this document and all licensed material available for it are provided by
         IBM under terms of the IBM Customer Agreement, IBM International Program License Agreement or any
         equivalent agreement between us.

         Any performance data contained herein was determined in a controlled environment. Therefore, the
         results obtained in other operating environments may vary significantly. Some measurements may have
         been made on development-level systems and there is no guarantee that these measurements will be
         the same on generally available systems. Furthermore, some measurements may have been estimated
         through extrapolation. Actual results may vary. Users of this document should verify the applicable data
         for their specific environment.

         Information concerning non-IBM products was obtained from the suppliers of those products, their
         published announcements or other publicly available sources. IBM has not tested those products and
         cannot confirm the accuracy of performance, compatibility or any other claims related to non-IBM
         products. Questions on the capabilities of non-IBM products should be addressed to the suppliers of
         those products.

         All statements regarding IBM's future direction or intent are subject to change or withdrawal without
         notice, and represent goals and objectives only.

         This information is for planning purposes only. The information herein is subject to change before the
         products described become available.

         This information contains examples of data and reports used in daily business operations. To illustrate
         them as completely as possible, the examples include the names of individuals, companies, brands, and
         products. All of these names are fictitious and any similarity to the names and addresses used by an
         actual business enterprise is entirely coincidental.

         COPYRIGHT LICENSE:

         This information contains sample application programs in source language, which illustrate programming
         techniques on various operating platforms. You may copy, modify, and distribute these sample programs
         in any form without payment to IBM, for the purposes of developing, using, marketing or distributing
         application programs conforming to the application programming interface for the operating platform
         for which the sample programs are written. These examples have not been thoroughly tested under
         all conditions. IBM, therefore, cannot guarantee or imply reliability, serviceability, or function of these
         programs. The sample programs are provided "AS IS", without warranty of any kind. IBM shall not be
         liable for any damages arising out of your use of the sample programs.

         Each copy or any portion of these sample programs or any derivative work, must include a copyright
         notice as follows:

          (your company name) (year). Portions of this code are derived from IBM Corp. Sample Programs.

          Copyright IBM Corp. _enter the year or years_.
```

```

```

Programming interface information


```cobol

```cobol

```cobol
         This ILE COBOL Language Reference publication documents intended Programming Interfaces that allow
         the customer to write programs to obtain the services of IBM i.
```

```

```

Trademarks


```cobol

```cobol

```cobol
         IBM, the IBM logo, and ibm.com are trademarks or registered trademarks of International Business
         Machines Corp., registered in many jurisdictions worldwide. Other product and service names might be
         trademarks of IBM or other companies. A current list of IBM trademarks is available on the Web at
         "Copyright and trademark information" at www.ibm.com/legal/copytrade.shtml.

         Adobe, the Adobe logo, PostScript, and the PostScript logo are either registered trademarks or
         trademarks of Adobe Systems Incorporated in the United States, and/or other countries.
```

```

```

642 Notices

```cobol

```cobol

```cobol
         Microsoft, Windows, Windows NT, and the Windows logo are trademarks of Microsoft Corporation in the
         United States, other countries, or both.
         UNIX is a registered trademark of The Open Group in the United States and other countries.
         Java and all Java-based trademarks and logos are trademarks of Oracle, Inc. in the United States, other
         countries, or both.
         Other product and service names might be trademarks of IBM or other companies.
```

```

```

Terms and conditions


```cobol

```cobol

```cobol
         Permissions for the use of these publications is granted subject to the following terms and conditions.
         Personal Use: You may reproduce these publications for your personal, noncommercial use provided that
         all proprietary notices are preserved. You may not distribute, display or make derivative works of these
         publications, or any portion thereof, without the express consent of IBM.
         Commercial Use: You may reproduce, distribute and display these publications solely within your
         enterprise provided that all proprietary notices are preserved. You may not make derivative works of
         these publications, or reproduce, distribute or display these publications or any portion thereof outside
         your enterprise, without the express consent of IBM.
         Except as expressly granted in this permission, no other permissions, licenses or rights are granted, either
         express or implied, to the publications or any information, data, software or other intellectual property
         contained therein.
         IBM reserves the right to withdraw the permissions granted herein whenever, in its discretion, the use
         of the publications is detrimental to its interest or, as determined by IBM, the above instructions are not
         being properly followed.
         You may not download, export or re-export this information except in full compliance with all applicable
         laws and regulations, including all United States export laws and regulations.
         IBM MAKES NO GUARANTEE ABOUT THE CONTENT OF THESE PUBLICATIONS. THE PUBLICATIONS
         ARE PROVIDED "AS-IS" AND WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED,
         INCLUDING BUT NOT LIMITED TO IMPLIED WARRANTIES OF MERCHANTABILITY, NON-INFRINGEMENT,
         AND FITNESS FOR A PARTICULAR PURPOSE.

                                                                                                                                       Notices 643
```

```

```

Index                                          ACCEPT statement (continued)

```cobol

```cobol

```cobol
                                                     data transfer 263
```

```

```

Special Characters                                   feedback 267

```cobol

```cobol

```cobol
                                                     floating-point and 263, 267-269, 274
```

```

```

- (minus)                                            Local Data Area 267

```cobol

```cobol

```cobol
      SIGN clause 202                                mnemonic-name in 84, 263
      symbol in PICTURE clause 186                   program initialization parameters 268
      use in PICTURE character-string 186            Session I/O 282
                                                     system information transfer 265
```

```

```

, (comma)                                            workstation I/O 270

```cobol

```cobol

```cobol
      insertion character 193                        YYYYDDD phrase 265
      symbol in PICTURE clause 183, 186              YYYYMMDD phrase 265
```

```

```

. (period)                                     ACCEPT statement, extended

```cobol

```cobol

```cobol
      actual decimal point 193                       COBOL/2 considerations 632
      insertion character 193                        common with extended DISPLAY 280
      period 193                                     data categories handled by 274
      symbol in PICTURE clause 183, 184, 187         phrases
                                                           syntax checked only 280
```

```

```

(/) comment line 47
(compiler directive indicator)                 ACCEPT/DISPLAY, COBOL/2 considerations 632

```cobol

```cobol

```cobol
                                               access mode
      compiler directive 569
```

```

```

* (asterisk)                                         data organizations and 114

```cobol

```cobol

```cobol
                                                     description 110
      symbol in PICTURE clause 181                   dynamic
```

```

```

*> (floating comment indicator) 47
*CBL (*CONTROL) statement 535                              DELETE statement 310
*CONTROL (*CBL) statement 535                              description 114
*INZDLT, effects of 112                                    READ statement 384
*PRTCORR option 255                                  random
/ (slash)                                                  description 114

```cobol

```cobol

```cobol
                                                           READ statement 384
      comment line 47                                sequential
      insertion character 193                              description 114
      symbol in PICTURE clause 183, 186                    READ statement 384
```

```

```

+ (plus)                                       ACCESS MODE clause

```cobol

```cobol

```cobol
      insertion character 194, 196                   description 110
      SIGN clause 202                                DYNAMIC 103
      symbol in PICTURE clause 186                   RANDOM 103
```

```

```

>> (compiler directive indicator)                    SEQUENTIAL 101

```cobol

```cobol

```cobol
      DEFINE directive 569                     ACOS function 496
      EVALUATE directive 571                   ACQUIRE statement
      IF directive 574                               description and format 284
```

```

```

$ (currency)                                   actual decimal point

```cobol

```cobol

```cobol
      insertion character 194                        definition 40
      symbol in PICTURE clause 184, 186              in PICTURE clause 183
                                               ADD statement
```

```

```

Numerics                                             common phrases 254

```cobol

```cobol

```cobol
                                                     CORRESPONDING phrase 287
```

```

```

0                                                    description and format 285

```cobol

```cobol

```cobol
      insertion character 193                        floating-point and 286
      symbol in PICTURE clause 183, 186        ADD-DURATION function 497
                                               additional notes on field names 554
```

```

```

66, RENAMES data description entry 199         additional notes on format names 554
77, item description entry 136                 ADDRESS OF
88, condition-name data description entry 159        description 132
9, symbol in PICTURE clause 183, 184, 186      ADDRESS OF special register

```cobol

```cobol

```cobol
                                                     and pointer items 218
```

```

```

A                                                    description 132

```cobol

```cobol

```cobol
                                                     implicit specification 218
```

```

```

A

```cobol

```cobol

```cobol
      symbol in PICTURE clause 182, 186                                                                   Index 645
```

```

```

ACCEPT statement

```cobol

```cobol

```cobol
      attribute data 269
      data area 282
```

```

```

ADDRESS OF special register (continued)     alphanumeric (continued)

```cobol

```cobol

```cobol
      intrinsic functions and 132                 edited item (continued)
                                                        PICTURE clause 189
```

```

```

addresses of items 132                            item
ADVANCING phrase, in WRITE statement 460                alignment rules 137
AFTER phrase                                            elementary move rules 358

```cobol

```cobol

```cobol
                                                        INSPECT statement 346
      INSPECT statement 347                             PICTURE clause 189
      PERFORM statement 376
      with REPLACING 350                    alphanumeric arguments 488
      with TALLYING 349                     ALSO phrase
      WRITE statement 460
```

```

```

alias name 544                                    ALPHABET clause 87
aligning data                                     EVALUATE statement 331

```cobol

```cobol

```cobol
      JUSTIFIED clause 170                  ALTER statement
      SYNCHRONIZED clause 202                     description and format 290
```

```

```

alignment of pointers 218                         GO TO statement and 338
ALL                                         altered GO TO statement 338

```cobol

```cobol

```cobol
      figurative constant 32                ALTERNATE RECORD KEY clause 117
      phrase of INSPECT statement 349       AND CONTINUE RUN UNIT phrase 334
      SEARCH statement 415                  AND logical operator 245
      UNSTRING statement 451                ANNUITY function 498
```

```

```

ALL literal                                 Area A (cols. 8-11) 45

```cobol

```cobol

```cobol
      INSPECT statement 346                 Area B (cols. 12-72) 46
      STOP statement 441                    arguments
      STRING statement 443                        figurative constants 31
      UNSTRING statement 451                arithmetic expression
```

```

```

ALL Subscripting 53, 57, 490                      COMPUTE statement 308
ALLOCATE statement                                description 231

```cobol

```cobol

```cobol
      description and format 287                  EVALUATE statement 331
```

```

```

ALPHABET clause                                   relation condition 237

```cobol

```cobol

```cobol
      CODE-SET clause 86                    arithmetic operator
      COLLATING SEQUENCE phrase 86                description 232
      description 85                              list of 31
      format 82                                   permissible symbol pairs 232
      NATIVE phrase 86                      arithmetic operators 20
      NLSSORT phrase 86                     arithmetic statements
      PROGRAM COLLATING SEQUENCE clause 86        ADD 285
```

```

```

alphabet-name                                     common phrases 254

```cobol

```cobol

```cobol
      description 86                              COMPUTE 308
      MERGE statement 354                         DIVIDE 324
      PROGRAM COLLATING SEQUENCE clause 82        list of 257
```

```

```

alphabet-name-1                                   multiple results 258

```cobol

```cobol

```cobol
      SORT statement 432                          MULTIPLY 364
```

```

```

alphabetic                                        operands 257

```cobol

```cobol

```cobol
      ALL Subscripting 490                        programming notes 258
      character                                   SUBTRACT 447
                                            ASCENDING KEY phrase
            ACCEPT statement 263                  collating sequence 176
      class and category 136                      description 353
      edited item                                 floating-point and 176
                                                  MERGE statement 353
            alignment rules 137                   OCCURS clause 175
      item                                        SORT statement 429, 430
                                            ASCENDING phrase
            alignment rules 137                   floating-point and 353, 354
            elementary move rules 358       ASCII
            INSPECT statement 346                 collating sequence 593
            PICTURE clause 187                    converting to EBCDIC 506
```

```

```

ALPHABETIC class test 234                         specifying in SPECIAL-NAMES paragraph 86
ALPHABETIC-LOWER class test 234             ASIN function 498
ALPHABETIC-UPPER class test 234             ASSIGN clause
alphanumeric                                      description 106

```cobol

```cobol

```cobol
      class and category                          SELECT clause and 105
            alignment rules 137             assigning index values 418
            description 136                 assignment-name
      edited item
            elementary move rules 358
            INSPECT statement 346
```

```

```

assignment-name (continued)                  C

```cobol

```cobol

```cobol
      ASSIGN clause 106
      RERUN clause 123                       CALL identifier 301
                                             CALL procedure-pointer 301
```

```

```

asterisk (*)                                 CALL statement

```cobol

```cobol

```cobol
      comment line 47
      insertion character 196                      BY CONTENT 297
      symbol in PICTURE clause 181, 186            BY REFERENCE 296
                                                   BY VALUE 298
```

```

```

at end condition                                   CANCEL statement and 303

```cobol

```cobol

```cobol
      RETURN statement 404                         considerations 301
                                                   description and format 291
```

```

```

AT END phrase                                      EXIT PROGRAM statement 334

```cobol

```cobol

```cobol
      RETURN statement 404                         GIVING/RETURNING 300
      SEARCH statement 412                         IN LIBRARY phrase 295, 304
                                                   Linkage Section 228
```

```

```

AT END-OF-PAGE phrase 461                          NOT ON EXCEPTION phrase 301
ATAN function 499                                  ON EXCEPTION 300
attribute data 618                                 ON OVERFLOW 301
AUTHOR paragraph                                   ON OVERFLOW phrase 291

```cobol

```cobol

```cobol
                                                   Procedure Division header 227
      description 76                               program termination statements 291
      format 73                                    subprogram linkage 291
```

```

```

auxiliary storage file 607                         transfer of control 67
availability of a file 373                   called program
availability of records 261                        description 291

```cobol

```cobol

```cobol
                                             calling program
```

```

```

B                                                  description 291

```cobol

```cobol

```cobol
                                             CANCEL statement 303
```

```

```

B                                            categories of data, concepts 136

```cobol

```cobol

```cobol
      insertion character 193                category of data
      symbol in PICTURE clause 182, 186            alphabetic items 187
                                                   alphanumeric items 189
```

```

```

basic national literal 36                          alphanumeric-edited items 189
BEFORE phrase                                      numeric items 187

```cobol

```cobol

```cobol
                                                   numeric-edited items 188
      INSPECT statement 347                        relationship to class of data 136
      PERFORM statement 376                  CHAR function 499
      with REPLACING 350                     character code set
      with TALLYING 349                            CODE-SET clause 155
      WRITE statement 460                          specifying in SPECIAL-NAMES paragraph 86
```

```

```

bibliography 635                             character set, COBOL definition 25
BINARY 211                                   character-string
binary arithmetic operators 232                    COBOL word 28
binary data item, DISPLAY statement 313            in DBCS 27
BINARY phrase in USAGE clause 211                  in SBCS 26
binary search 415                                  literal 34
bit configuration of hexadecimal digits 216        PICTURE 40
blank line 47                                      representation in PICTURE clause 186
BLANK WHEN ZERO clause                             size determination 139

```cobol

```cobol

```cobol
      description 163                        characters allowed
      floating-point and 164                       COBOL program 25
      USAGE IS INDEX clause 164, 217         CHARACTERS phrase
```

```

```

BLOCK CONTAINS clause                              BLOCK CONTAINS clause 148

```cobol

```cobol

```cobol
      description 148                              INSPECT statement 349, 350
```

```

```

boolean conditions                                 MEMORY SIZE clause 81

```cobol

```cobol

```cobol
      description 577                              RECORD clause 149
```

```

```

Boolean Data                                       USAGE clause and 148

```cobol

```cobol

```cobol
      definition 160                         characters, replaced in alias name 544
      format 160                             characters, replaced in field name 544
```

```

```

Boolean Literal                              CLASS clause

```cobol

```cobol

```cobol
      description 136                              description 88
      Separators 41                                floating-point 89
      ZERO, ZEROS, ZEROES 33                       format 82
```

```

```

boundary violations 112                      class condition
BY CONTENT phrase

```cobol

```cobol

```cobol
      floating-point and 297                                                                            Index 647
```

```

```

BY REFERENCE phrase

```cobol

```cobol

```cobol
      floating-point and 228, 296
```

```

```

BY VALUE phrase

```cobol

```cobol

```cobol
      floating-point and 298
```

```

```

class condition (continued)                         comma (,) (continued)

```cobol

```cobol

```cobol
      ALPHABETIC class test 234                           punctuation rules 42
      ALPHABETIC-LOWER class test 234                     separator, rules for using 42
      ALPHABETIC-UPPER class test 234                     symbol in PICTURE clause 183, 186
      class-name class test 234
      description 233                               comment
      intrinsic functions and 234                         characters valid in 40
      NUMERIC class test 234                              entry
                                                                definition 40
```

```

```

class-name class test 234                                       Identification Division 42
classes of data 136                                       line
classes of data, concepts 136                                   definition 40
clause                                                          description 47

```cobol

```cobol

```cobol
                                                                in library text 537
      definition 43
      sequence 44                                   comment character-string, definition 25
```

```

```

clearing of files 369, 371                          COMMIT statement
CLOSE statement 305
COBOL                                                     format 307

```cobol

```cobol

```cobol
      language structure 25                         COMMITMENT CONTROL clause
      program structure 69
      reference format 44                                 description 126
```

```

```

COBOL characters 25                                 COMMON clause 75
COBOL source program                                common considerations

```cobol

```cobol

```cobol
      END PROGRAM header 46, 71
      general structure 69                                extended ACCEPT and DISPLAY 280
```

```

```

COBOL word                                          common processing facilities 259

```cobol

```cobol

```cobol
      context-sensitive 30                          COMP-3 items
      function-name 30
      reserved word 31                                    and performance 212
      system-name 30                                comparison
      user-defined word 28
```

```

```

COBOL/2 considerations, ACCEPT/DISPLAY 632                date-time 240
CODE-SET clause                                           floating-point 240

```cobol

```cobol

```cobol
      ALPHABET clause 87                                  floating-point and 244
      description 155                                     in EVALUATE statement 332
      NATIVE phrase and 155                               nonnumeric operands 242
      SIGN IS SEPARATE clause and 155                     numeric and nonnumeric operands 242
      USAGE clause and 155                                numeric operands 242
```

```

```

collating sequence                                        of index data items 244

```cobol

```cobol

```cobol
      ASCENDING/DESCENDING KEY phrase and 176             of index-names 244
      ASCII 593                                           rules for COPY statement 540
      default 82                                          rules for INSPECT statement 347
      EBCDIC 590                                    compile-time arithmetic expressions
      specified in OBJECT-COMPUTER paragraph 82           description 578
      specified in SPECIAL-NAMES paragraph 86       compiler directive 569
```

```

```

COLLATING SEQUENCE phrase                           compiler limits for ILE COBOL 581

```cobol

```cobol

```cobol
      ALPHABET clause 86                            compiler output, suppressing 535, 537
      MERGE statement 354                           compiler-directing statements
      SORT statement 432                                  COPY 536
```

```

```

colon                                                     description 535

```cobol

```cobol

```cobol
      separator, rules for using 42                       EJECT 561
```

```

```

column 7                                                  ENTER 328

```cobol

```cobol

```cobol
      asterisk (*) specifies comment 47                   SKIP1/2/3 564
      indicator area 46                                   TITLE 564
      slash (/) specifies comment 47                      USE 565
```

```

```

combined condition                                  complex conditions

```cobol

```cobol

```cobol
      description 246                                     abbreviated combined relation 248
      evaluation rules 247                                combined condition 246
      logical operators and evaluation results 247        description 245
      order of evaluation 248                             negated simple 246
      permissible element sequences 246             complex OCCURS DEPENDING ON (OCO) clause 177, 629
```

```

```

comma (,)                                           composite of operands 257

```cobol

```cobol

```cobol
      Configuration Section 80                      COMPUTATIONAL (COMP) 212
      DECIMAL-POINT IS COMMA clause 93, 183, 184    COMPUTATIONAL-1 211, 216, 221
      insertion character 193                       COMPUTATIONAL-1 (COMP-1) 212
                                                    COMPUTATIONAL-2 211, 216, 221
```

```

```

648 IBM i: ILE COBOL Language Reference             COMPUTATIONAL-2 (COMP-2) 212

```cobol

```cobol

```cobol
                                                    COMPUTATIONAL-3 (COMP-3) 212
                                                    COMPUTATIONAL-4 (COMP-4) 213
                                                    COMPUTATIONAL-5 (COMP-5) 213
```

```

```

COMPUTE statement                              CONSTANT clause (continued)

```cobol

```cobol

```cobol
      common phrases 255                             CONSTANT Clause 161
      description and format 308
      floating-point and 309                   constant conditional expressions
                                                     description 576
```

```

```

computer-name

```cobol

```cobol

```cobol
      OBJECT-COMPUTER paragraph 81             context-sensitive words
      SOURCE-COMPUTER paragraph 80                   description 30
      system-name 80, 81                             in the ILE COBOL language 596
```

```

```

condition                                      continuation

```cobol

```cobol

```cobol
      abbreviated combined relation 248              area 44
      class 233                                      lines 46, 47
      combined 246
      complex 245                              CONTINUE statement 309
      condition-name 236                       control transfer
      EVALUATE statement 331
      IF statement 339                               explicit 66
      intrinsic function evaluation of 248           implicit 66
      negated simple 246                       CONTROL-AREA clause 120
      PERFORM UNTIL statement 376              conversion of data, DISPLAY statement 313
      relation 237                             conversion specifiers 167, 547, 548
      SEARCH statement 413                     CONVERT-DATE-TIME function 499
      sign 244                                 converting data items
      simple 233                                     between CCSIDs 506
      switch-status 245                        CONVERTING phrase 350
                                               COPY DDS 554
```

```

```

condition-name                                 COPY DDS, use with indicators 551

```cobol

```cobol

```cobol
      and conditional variable 159             COPY libraries, references to 52
      condition                                COPY statement
            description and format 236               and externally described data 548
      date-time and 223                              and EXTERNALLY-DESCRIBED-KEY 548
      rules for values 223                           and floating-point 554
      SEARCH statement 415                           comparison rules 540
      SET statement 421                              COPY statement 560
      SPECIAL-NAMES paragraph 85                     COPY statement and 539
      switch status condition 85                     data field structures 550, 551
                                                     date, time, timestamp fields 554
```

```

```

conditional compilation                              DDS and use of 544

```cobol

```cobol

```cobol
      description 569                                DDS results 551
      directives                                     description and format 536
            DEFINE directive 569                     example 539, 541
            EVALUATE directive 571                   floating-point and 554
            IF directive 574                         generated record formats 545
      examples 575                                   generation of I-O formats 552
      predefined compilation variables 578           redefinition of formats 553
                                                     replacement rules 540
```

```

```

conditional expression                               REPLACING phrase 537

```cobol

```cobol

```cobol
      description 233                                SUBSTITUTE phrase 545
                                                     SUPPRESS phrase 537
```

```

```

conditional expressions                              variable-length fields 556

```cobol

```cobol

```cobol
      boolean conditions 577                   CORRESPONDING (CORR) phrase
      compile-time arithmetic expressions 578        ADD statement 287
      constant conditional expressions 576           description 287
      defined condition expressions 577              MOVE statement 357
                                                     SUBTRACT statement 449
```

```

```

conditional GO TO statement 337                      with ON SIZE ERROR phrase 256
conditional statements                         CORRESPONDING phrase, effects of 255

```cobol

```cobol

```cobol
                                               COS function 501
      description 252                          COUNT IN phrase
      IF statement 339                               XML GENERATE statement 473
      list of 252                              COUNT IN phrase, UNSTRING statement 452
      PERFORM statement 376                    CR (credit)
```

```

```

conditional variable                                 insertion character 194

```cobol

```cobol

```cobol
      and condition-name entries 159                 symbol in PICTURE clause 183, 184, 187
      description 159                          CRT STATUS clause
```

```

```

Configuration Section                                description 90

```cobol

```cobol

```cobol
      description 79                           currency sign 184
      OBJECT-COMPUTER paragraph 81             CURRENCY SIGN clause
      SPECIAL-NAMES paragraph 82
```

```

```

CONSOLE IS CRT clause 89                                                                                  Index 649
CONSTANT clause
CURRENCY SIGN clause (continued)                            Data Division (continued)

```cobol

```cobol

```cobol
      description 91                                              EXTERNAL clause 146
      floating-point and 92                                       file description (FD) entry 146
                                                                  format 129
```

```

```

currency string                                                   GLOBAL clause 148

```cobol

```cobol

```cobol
      multiple character 92                                       levels of data 134
      single character 92                                         organization 129
                                                                  punctuation in 42
```

```

```

currency symbol ($)                                               sort description (SD) entry 146

```cobol

```cobol

```cobol
      in PICTURE clause 184                                       structure
      insertion character 194                                           File Section 129, 130
      specifying 92                                                     Linkage Section 129, 132
                                                                        Local-Storage Section 131
```

```

```

CURRENT-DATE function 501                                               Working-Storage Section 129,
CURSOR clause 93                                                        131

```cobol

```cobol

```cobol
                                                                  types of data 133
```

```

```

D

```cobol

```cobol

```cobol
                                                            data field structures 549
```

```

```

data                                                        data flow

```cobol

```cobol

```cobol
      alignment 137
      categories 187                                              UNSTRING statement 453
      classes 136                                           data item
      format of standard 139
      hierarchies used in qualification 50, 133                   data description entry 156
      levels 134                                                  description entry definition 131
      reference, methods of 48                                    floating-point 138, 139
      relationships among data 133                                record description entry 156
      signed 139                                            data manipulation statements
      truncation of 139, 170                                      INITIALIZE 340
                                                                  INSPECT 343
```

```

```

data category                                                     list of 259

```cobol

```cobol

```cobol
      alphabetic items 187                                        MOVE 356
      alphanumeric items 189                                      RELEASE 403
      alphanumeric-edited items 189                               RETURN 403
      numeric items 187                                           SET 418
      numeric-edited items 188                                    STRING 442
                                                                  UNSTRING 450
```

```

```

data conversion, DISPLAY statement 313                            WRITE 457
data description entry                                      data organization

```cobol

```cobol

```cobol
                                                                  access modes and 114
      BLANK WHEN ZERO clause 163                                  definition 112
      data-name 163                                               indexed 113
      description 156                                             relative 112
      EXTERNAL clause 164                                         sequential 112
      floating-point usage 156, 171, 176                    DATA RECORDS clause
      format                                                      description 152
                                                            data types
            general format 156                                    TYPE clause 207
            level-66 format (previously defined items) 159        TYPEDEF clause 207
            level-88 format (condition-names) 159           data-name
      FORMAT clause 165, 166                                      data description entry 163
      GLOBAL clause 168                                           duplication restriction 51
      indentation and 136                                         qualification format 51
      JUSTIFIED clause 169                                  DATE 93, 165, 265
      level-number description 162                          date fields, COPY DDS 554
      LOCALE phrase 166                                     DATE-COMPILED paragraph
      OCCURS clause 172                                           description 76
      OCCURS DEPENDING ON (ODO) clause 177                        format 73
      PICTURE clause 180                                    DATE-OF-INTEGER function 502
      REDEFINES clause 196                                  date-time data types
      RENAMES clause 199                                          ACCEPT statement 263
      SIGN clause 201                                             ADD-DURATION function 497
      SYNCHRONIZED clause 202                                     ADDRESS OF special register 133
      two level-01 entries and external clause 49                 alignment rules 138
      TYPE clause 207                                             ASCENDING/DESCENDING KEY phrase and 176
      TYPEDEF clause 207                                          BY REFERENCE phrase 228
      VALUE clause 220                                            BY VALUE phrase 228
```

```

```

Data Division

```cobol

```cobol

```cobol
      COPY DDS statement 544
      data description entry 156
      data relationships 133
```

```

```

date-time data types (continued)            DATFMT DDS keyword 167

```cobol

```cobol

```cobol
      CALL statement                        DATFMT keyword 547, 554
            BY CONTENT phrase 297           DAY 266
            BY REFERENCE phrase 297         DAY-OF-INTEGER function 502
            BY VALUE phrase 298             DAY-OF-WEEK 266
            GIVING/RETURNING phrase 300     DAY-TO-YYYYDDD function 504
      category, defining 136                DB (debit)
      class condition and 234
      comparisons, description 243                insertion character 194
      condition names and 223                     symbol in PICTURE clause 183, 184, 187
      conversion specifiers 94, 167, 547    DB-FORMAT-NAME special register 33, 262
      CONVERT-DATE-TIME 499                 DD name 544
      COPY DDS 547                          DDR name 544
      data field structures 550, 551        DDS name 544
      DATFMT DDS keyword 167                DDSR name 544
      DATFMT keyword 547, 554               de-editing
      DISPLAY statement 313, 317, 319, 322        definition 358
      EVALUATE statement 331                DEBUG-ITEM special register 33
      EXTRACT-DATE-TIME 506                 debugging line
      FIND-DURATION 507                           definition 47, 81
      FORMAT clause 93, 165                       WITH DEBUGGING MODE clause 81
      FORMAT OF special register 168        DEBUGGING MODE clause 80
      GIVING/RETURNING phrase 229           decimal point (.) 255
      indicator structures 551              DECIMAL-POINT IS COMMA clause
      LC_TIME locale category 425                 description 93
      LENGTH OF special register 299              format 82
      LIKE clause and 170, 171              declarative procedures
      LOCALE phrase 96, 166                       description and format 229
      LOCALE-DATE 511                             EXCEPTION/ERROR 565
      LOCALE-TIME 511                             PERFORM statement 374
      MOVE statement                              USE statement 229
            elementary moves 361            DECLARATIVES keyword
            receiver 360                          begin in Area A 45
            usage 358                       Declaratives Section 229
      nonnumeric comparisons 240            DEFINE directive 569
      numeric comparisons 240               defined condition expressions
      OCCURS clause and 173                       description 577
      PACKED-DECIMAL 211                    DELETE statement
      PICTURE clause and 181                      access considerations 310
      PICTURE clause usage 166                    device considerations 310
      READ statement 388                          format and description 309
      REDEFINES clause and 197                    inhibition of 310
      RELEASE statement 403                       organization considerations 310
      RENAMES clause and 200                      with duplicate keys 311
      SEARCH statement 412, 415             deleted records, initializing files with 112
      SET statement 421                     DELIMITED BY phrase
      SIZE phrase 95, 166                         STRING 443
      size, defining 139                          UNSTRING statement 451
      SORT statement 429                    delimited scope statement 252
      START statement 436                   delimiter
      SUBTRACT-DURATION 524                       INSPECT statement 350
      SYNCHRONIZED clause and 204                 UNSTRING statement 451
      TEST-DATE-TIME 526                    DELIMITER IN phrase, UNSTRING statement 452
      TIMFMT DDS keyword 167                DEPENDING phrase
      TIMFMT keyword 548                          GO TO statement 337
      UPON phrase 323                             OCCURS clause 177
      usage 166                             DESCENDING KEY phrase
      VALUE clause and 221, 223                   collating sequence 176
      WHEN-COMPILED special register 363          description 353
      WRITE statement 460                         floating-point and 176
                                                  MERGE statement 353
```

```

```

DATE-TO-YYYYMMDD function 503                     OCCURS clause 175
DATE-WRITTEN paragraph                            SORT statement 429, 430

```cobol

```cobol

```cobol
                                            DESCENDING phrase
      description 76                              floating-point and 353, 354
      format 73
                                                                                                       Index 651
```

```

```

disk device type 607                              editing
DISPLAY phrase in USAGE clause 213                      fixed insertion 194
DISPLAY statement                                       floating insertion 194

```cobol

```cobol

```cobol
                                                        replacement 196
      batch and interactive 315                         signs 139
      common with extended ACCEPT 280                   simple insertion 192
      Data Area 322                                     special insertion 193
      data transfer 313                                 suppression 196
      field size 315
      floating-point and 313, 314, 317, 319, 320  efficiency
      IN LIBRARY phrase 324                             and COMP-3 (packed decimal) items 212
      local data area 316                               and S in PICTURE clause 183
      location of output 316
      positioning of items 318                    eject page 47
      session I/O 322                             EJECT statement 561
      suspension of program 316                   elementary item
      table items 321
      workstation I/O 317                               alignment rules 137
```

```

```

DISPLAY statement, extended                             basic subdivisions of a record 134

```cobol

```cobol

```cobol
      COBOL/2 considerations 632                        classes and categories 136
      data categories handled by 274                    MOVE statement 358
      phrases 319                                       nonnumeric operand comparison 242
```

```

```

DISPLAY-OF function 504                                 size determination in program 139
DIVIDE statement                                        size determination in storage 139

```cobol

```cobol

```cobol
      common phrases 255                          elementary move rules 358
      description and format 324                  ELSE NEXT SENTENCE phrase 339
      floating-point and 326, 327                 END DECLARATIVES keyword 229
      REMAINDER phrase 327                        END PROGRAM header
```

```

```

division header                                         description 46, 71

```cobol

```cobol

```cobol
      format, Environment Division 79             END-IF phrase 339
      format, Identification Division 73          end-of-file processing 305
      specification of 45                         END-OF-PAGE phrase 461
```

```

```

DO-UNTIL structure, PERFORM statement 376         END-PERFORM phrase 374
DO-WHILE structure, PERFORM statement 376         END-XML phrase
Double-Byte Character Set (DBCS)                        XML GENERATE statement 474

```cobol

```cobol

```cobol
      alignment rules 138                               XML PARSE statement 479
      character-strings 27                        ENTER statement 328
      data items 190                              entry
      DISPLAY-1 phrase 217                              definition 43
      literals 34                                 Environment Division
      mixed literals 38                                 Configuration Section
      separators 41
      SPACE/SPACES 31                                         OBJECT-COMPUTER paragraph 81
      using in comments 77                                    SOURCE-COMPUTER paragraph 80
```

```

```

DOWN BY phrase, SET statement 419, 423                        SPECIAL-NAMES paragraph 82
DROP statement                                          Input-Output Section

```cobol

```cobol

```cobol
      description 327                                         FILE-CONTROL paragraph 101
```

```

```

DUPLICATES phrase                                             I-O-CONTROL paragraph 121

```cobol

```cobol

```cobol
      KEY phrase 436                                    punctuation in 42
      SORT statement 431, 432                     environment-name
      START statement 436                               SPECIAL-NAMES paragraph 84
```

```

```

dynamic access mode                               EOP phrase 461

```cobol

```cobol

```cobol
      data organization and 114                   equal sign (=) 237
      DELETE statement 310                        EQUAL TO relational operator 237
      description 114                             ERROR declarative statement 565
      READ statement 384                          error handling 612
                                                  EVALUATE directive 571
```

```

```

E                                                 EVALUATE statement

```cobol

```cobol

```cobol
                                                        comparing operands 332
```

```

```

EBCDIC                                                  determining truth value 332

```cobol

```cobol

```cobol
      CODE-SET clause 155                               floating-point and 331
      CODE-SET clause and 155                           format and description 328
      collating sequence 590                      evaluation rules
      converting to ASCII 506                           combined conditions 247
      specifying in SPECIAL-NAMES paragraph 86          EVALUATE statement 332
                                                        nested IF statement 339
```

```

```

652 IBM i: ILE COBOL Language Reference           EXCEPTION declarative statement 565

```cobol

```cobol

```cobol
                                                  EXCEPTION/ERROR declarative
```

```

```

EXCEPTION/ERROR declarative (continued)  file (continued)

```cobol

```cobol

```cobol
      CLOSE statement 306                      labels 151
      DELETE statement 311
      description and format 565         file organization
                                               indexed 113
```

```

```

execution flow                                 LINAGE clause 153

```cobol

```cobol

```cobol
      ALTER statement changes 290              relative 112
      PERFORM statement changes 373            sequential 112
```

```

```

EXIT PARAGRAPH statement                 file position indicator

```cobol

```cobol

```cobol
      format and description 335               and COPY statement 548, 551
                                               description 261
```

```

```

EXIT PERFORM statement

```cobol

```cobol

```cobol
      format and description 335         file positioning 369-372
                                         File Section
```

```

```

EXIT PROGRAM statement

```cobol

```cobol

```cobol
      AND CONTINUE RUN UNIT phrase 334         file-description entry 130
      format and description 334               format 129
                                               record-description entry 130
```

```

```

EXIT SECTION statement                   FILE STATUS clause

```cobol

```cobol

```cobol
      format and description 335               DELETE statement and 310
                                               description 119
```

```

```

EXIT statement                                 status key 259

```cobol

```cobol

```cobol
      format and description 333         file status key values 612
      PERFORM statement 375              file structure support summary 607
                                         FILE-CONTROL paragraph
```

```

```

explicit                                       ACCESS MODE clause 110

```cobol

```cobol

```cobol
      data attribute 64                        ALTERNATE RECORD KEY clause 117
      reference 64                             ASSIGN clause 106
      scope terminators 253                    description 101
                                               FILE STATUS clause 119
```

```

```

exponentiation                                 order of entries 101

```cobol

```cobol

```cobol
      exponential expression 232               RECORD KEY clause 115
      size error condition 256                 RELATIVE KEY clause 118
                                               RESERVE clause 108
```

```

```

exponentiation results 232                     SELECT clause 105
expression, arithmetic 231               file-name
EXTEND phrase                                  description 30

```cobol

```cobol

```cobol
                                               specifying on SELECT clause 105
      USE statement 566                  FILE-STREAM phrase
```

```

```

EXTERNAL clause                                XML GENERATE statement 473

```cobol

```cobol

```cobol
                                               XML PARSE statement 477
      data description entry 164         FILLER phrase
```

```

```

external decimal item                          CORRESPONDING phrase 163

```cobol

```cobol

```cobol
                                               data description entry 163
      DISPLAY statement 313                    FILLER phrase 163
      INSPECT statement 346                    INITIALIZE statement 342
```

```

```

EXTRACT-DATE-TIME function 506           FIND-DURATION function 507

```cobol

```cobol

```cobol
                                         FIRST phrase of INSPECT REPLACING 350
```

```

```

F                                        fixed insertion editing 194

```cobol

```cobol

```cobol
                                         fixed length
```

```

```

FACTORIAL function 507                         item, maximum length 156
FALSE phrase 331                               records 148
FD (File Description) entry                    table, OCCURS clause format 175

```cobol

```cobol

```cobol
                                         fixed page spacing, LINAGE clause 153
      BLOCK CONTAINS clause 148          floating comment indicator (*>)
      DATA RECORDS clause 152                  inline comment 47
      definition 130                     floating insertion editing 194
      description 139, 146               floating-point
      format 139, 146                          ACCEPT statement and 263, 267-269, 274
      LABEL RECORDS clause 151                 ADD statement and 286
      level indicator 133                      ASCENDING KEY phrase and 176
      physical record 133                      ASCENDING phrase and 353, 354
      RECORD clause 149                        BLANK WHEN ZERO clause and 164
```

```

```

field names, additional notes 554              BY CONTENT phrase and 297
figurative constant                            BY REFERENCE phrase 228, 240

```cobol

```cobol

```cobol
      DISPLAY statement 314                    BY REFERENCE phrase and 296
      functions and 32                         BY VALUE phrase and 298
      INSPECT statement 346
      list of 31                                                                                    Index 653
      numeric literals and 32
      STOP statement 441
      STRING statement 443
```

```

```

file

```cobol

```cobol

```cobol
      auxiliary storage 607
      data type 133
      definition 133
```

```

```

floating-point (continued)                           FREE statement (continued)

```cobol

```cobol

```cobol
      CLASS clause 89                                      description and format 336
      comparisons 244
      COMPUTE statement and 309                      FROM phrase
      COPY statement and 554                               ACCEPT statement 263
      CURRENCY SIGN clause 92                              SUBTRACT statement 448
      data items 138, 139                                  with identifier 260
      DESCENDING phrase and 353, 354                       WRITE statement 459
      DISPLAY statement and 313, 314, 317, 319, 320
      DIVIDE statement and 326, 327                  function
      editing rules 191                                    arguments 488
      EVALUATE statement and 331                           DBCS and 58
      fields 554                                           description 485
      floating-point and 539                               rules for usage 487
      GIVING phrase and 255                                syntax 58
      INITIALIZE statement and 341                         types of functions 486
      INSPECT statement and 347
      INTO phrase and 388, 444                       function-identifer
      key fields 554                                       name resolution 65
      LIKE clause and 170                                  syntax 58
      MERGE statement and 353
      MOVE statement and 358                         function-names
      MULTIPLY statement and 365                           in the ILE COBOL language 596
      nonnumeric comparisons 240
      numeric comparisons 240                        G
      OCCURS clause and 173
      PERFORM statement and 377                      G
      PICTURE clause and 181, 191                          symbol in PICTURE clause 186
      READ statement and 388
      RECORD KEY clause and 116                      GDDM, calling 302
      RELEASE statement and 403                      generation of I-O formats 552
      RENAMES clause and 200                         GIVING phrase
      REPLACING phrase and 342
      RETURN statement and 404                             ADD statement 286
      REWRITE statement and 406                            arithmetic 255
      rules for 40                                         DIVIDE statement 327
      SEARCH statement and 412, 415                        floating-point and 255
      SET statement and 418, 420, 421                      MERGE statement 355
      SIGN clause and 202                                  MULTIPLY statement 365
      sign condition and 244                               SORT statement 433
      SORT statement and 429                               SUBTRACT statement 449
      START statement and 436                        GLOBAL clause
      STOP statement and 441                               data description entry 168
      STRING statement and 443, 444                  GO TO statement
      SUBTRACT statement and 449                           altered 338
      SYNCHRONIZED clause and 204                          conditional 337
      UNSTRING statement and 452                           format and description 337
      USAGE clause and 211, 216                            PERFORM statement 375
      VALUE clause and 221, 223                            SEARCH statement 412
      VALUE OF clause and 152                              unconditional 337
      WRITE statement and 459, 463                   GOBACK statement
                                                           format and description 336
```

```

```

floatingcommentindicator(*>)                               GOBACK statement 336

```cobol

```cobol

```cobol
      description 47                                 Graphical Data Display Manager (GDDM), calling 302
                                                     graphics support 302
```

```

```

FOOTING phrase of LINAGE clause 153                  GREATER THAN OR EQUAL TO relational operator 237
format (record) level structures 549                 GREATER THAN symbol (>)
FORMAT clause                                              relation condition 237

```cobol

```cobol

```cobol
                                                     group item
      data description entry context 165, 166              class and categories 136
      LOCALE phrase 96                                     description 134
      SIZE phrase 95, 166                                  levels of data 134
      SPECIAL-NAMES context 93                             MOVE statement 363
```

```

```

format literals for locales 167                            nonnumeric operand comparison 242
format names, additional notes 554                   group level names 549
FORMAT OF special register 168                       group move rules 363
FREE statement

H                                                 index name (continued)

```cobol

```cobol

```cobol
                                                        SET statement 418
```

```

```

halting execution 440
hexadecimal digit bit configurations 216          INDEX phrase in USAGE clause 217
hexadecimal national literal 37                   INDEXED BY phrase, OCCURS clause 176
hexadecimal nonnumeric literal 38                 indexed files
HIGH-VALUE/HIGH-VALUES figurative

```cobol

```cobol

```cobol
                                                        DELETE statement 310
            constant                                    OPEN statement 366
      SPECIAL-NAMES paragraph 87                        START statement 438
```

```

```

hyphen (-), in the indicator area (column 7), 46        WRITE statement 462
hyphens                                           indexed organization

```cobol

```cobol

```cobol
      produced when copying alias names 544             access modes allowed 114
                                                        description 113
```

```

```

I                                                 indexing

```cobol

```cobol

```cobol
                                                        OCCURS clause 172
```

```

```

I-O-CONTROL paragraph                                   restrictions 55, 180

```cobol

```cobol

```cobol
      description 101                             indicator area 44
                                                  INDICATOR clause 162
```

```

```

I-O-FEEDBACK 84, 267                              indicator structures 550, 551
IBM extensions, format description 22             INITIAL clause 76
Identification Division                           initial state of program 76

```cobol

```cobol

```cobol
                                                  INITIALIZE statement
      description and format 73                         floating-point and 341
      optional paragraphs                         Input Output Section
                                                        FILE-CONTROL paragraph 101
            AUTHOR paragraph 76                         I-O-CONTROL paragraph 121
            DATE-COMPILED paragraph 76            INPUT phrase
            DATE-WRITTEN paragraph 76                   USE statement 565
            INSTALLATION paragraph 76             INPUT PROCEDURE phrase
            SECURITY paragraph 76                       RELEASE statement 403
      PROGRAM-ID paragraph 74                           SORT statement 432
```

```

```

identifier                                        Input-Output Section

```cobol

```cobol

```cobol
      and arithmetic expressions 231                    description 99
      description 231                                   format 99
```

```

```

identifier CALL 301                               input-output statements
IF directive 574                                        ACCEPT 262
IF statement                                            CLOSE 305

```cobol

```cobol

```cobol
      format and description 338                        DELETE 309
      nested IF 339                                     DISPLAY 313
```

```

```

ILE COBOL context-sensitive words 596                   EXCEPTION/ERROR procedures 566
ILE COBOL function-names 596                            format and description 366
ILE COBOL reserved words 599                            general description 259
imperative statement                                    OPEN 366

```cobol

```cobol

```cobol
      list of 250                                       READ 383
```

```

```

implicit                                                REWRITE 405

```cobol

```cobol

```cobol
      data attribute 64                                 START 434
      redefinition of storage area 146, 197             WRITE 457
      references 48                               insertion editing
      scope terminators 253                             fixed (numeric-edited items) 194
```

```

```

IN LIBRARY phrase                                       floating (numeric-edited items) 194

```cobol

```cobol

```cobol
      CALL statement 295, 304                           simple 192
      DISPLAY statement 324                             special
      SET statement 423, 426
```

```

```

in-line PERFORM statement 373                                 external floating-point items 193
indentation 46, 136                                           numeric-edited items 193
index                                             INSPECT statement

```cobol

```cobol

```cobol
      data item                                         AFTER phrase 350
            comparisons 244                             BEFORE phrase 350
            MOVE statement rules 357                    coding example 348
      MOVE statement evaluation 357                     comparison rules 347
```

```

```

index name                                              CONVERTING phrase 350

```cobol

```cobol

```cobol
      assigning values 418                              floating-point and 347
      comparisons 244                                   format and description 343
      data item definition 217                          REPLACING phrase 349
      OCCURS clause 177                           INSTALLATION paragraph
      PERFORM statement 383                             description 76
      SEARCH statement 412

                                                                                                 Index 655
```

```

```

INSTALLATION paragraph (continued)            intrinsic functions (continued)

```cobol

```cobol

```cobol
      format 73                                     MOD 516
                                                    name resolution 65
```

```

```

integer 39                                          national function 486
integer arguments 488                               numeric function 486
INTEGER function 508                                NUMVAL 517
integer places in an ir, calculation of 585         NUMVAL-C 518
INTEGER-OF-DATE function 509                        ORD 519
INTEGER-OF-DAY function 509                         ORD-MAX 520
INTEGER-PART function 510                           ORD-MIN 520
INTO identifier phrase of READ statement 387        organization 113
INTO phrase                                         PARMS 520

```cobol

```cobol

```cobol
                                                    PRESENT-VALUE 521
      DIVIDE statement 324                          RANDOM 521
      floating point and 452                        RANGE 522
      floating-point and 388, 444                   reference modification and 56
      RETURN statement 404                          REM 522
      STRING statement 444                          RETURN-CODE special register and 442
      UNSTRING statement 452                        REVERSE 523
      with identifier 260                           SIN 523
```

```

```

intrinsic functions                                 special registers and 33

```cobol

```cobol

```cobol
      access modes allowed 114                      SQRT 523
      ACOS 496                                      STANDARD-DEVIATION 524
      ADD-DURATION 497                              STRING statement and 445
      ADDRESS OF special register 132               subscripting and 53
      alphanumeric function 486                     SUBTRACT-DURATION 524
      ANNUITY 498                                   SUM 526
      ASIN 498                                      summary of 493
      ATAN 499                                      syntax, general 58
      boolean function 486                          TAN 526
      CHAR 499                                      TEST-DATE-TIME 526
      class conditions and 234                      UPPER-CASE 530
      condition evaluation and 248                  UTF8STRING 531
      context-sensitive words 596                   VARIANCE 531
      CONVERT-DATE-TIME 499                         WHEN-COMPILED 532
      COS 501                                       YEAR-TO-YYYY 532
      CURRENT-DATE 501
      DATE-OF-INTEGER 502                     invalid key condition
      date-time function 486                        common processing facility 260
      DATE-TO-YYYYMMDD 503
      DAY-OF-INTEGER 502                      INVALID KEY phrase
      DAY-TO-YYYYDDD 504                            DELETE statement 310
      DBCS and 35                                   DELETE statement and
      DBCS function 486                                   DELETE statement 310
      EXTRACT-DATE-TIME 506                         REWRITE statement 406
      FACTORIAL 507                                 START statement 437
      figurative constants and 32                   WRITE statement 464
      FIND-DURATION 507
      floating-point literals 490             IO CONTROL paragraph
      INTEGER 508                                   COMMITMENT CONTROL clause 126
      integer function 486                          description 121
      INTEGER-OF-DATE 509                           order of entries 121
      INTEGER-OF-DAY 509                            RERUN clause 123
      INTEGER-PART 510                              SAME AREA clause 124
      LENGTH 510                                    SAME RECORD AREA clause 124
      LENGTH OF special register and 299            SAME SORT AREA clause 125
      LOCALE-DATE 511                               SAME SORT-MERGE AREA clause 125
      LOCALE-TIME 511
      LOG 512                                 J
      LOG10 512
      LOWER-CASE 512                          JUSTIFIED clause
      MAX 513                                       condition-name 170
      MEAN 514                                      description and format 169
      MEDIAN 514                                    standard alignment rules 170
      MIDRANGE 515                                  STRING statement 444
      MIN 515                                       truncation of data 170
                                                    USAGE IS INDEX clause and 169
```

```

```

JUSTIFIED clause (continued)                         LIKE clause (continued)

```cobol

```cobol

```cobol
      VALUE clause and 170, 220                            description 170
                                                           floating-point and 170
```

```

```

K                                                          format 170

```cobol

```cobol

```cobol
                                                           rules and restrictions 171
```

```

```

key field

```cobol

```cobol

```cobol
      in the record area 311                         limits, ILE COBOL compiler 581
                                                     LINAGE clause
```

```

```

KEY phrase

```cobol

```cobol

```cobol
      OCCURS clause 175                                    description 153
      SEARCH statement 415                                 diagram of phrases 154
      SORT statement 429, 430                              LINAGE-COUNTER and 155
      START statement 436, 440                       LINAGE COUNTER special register
                                                           description 155
```

```

```

keyword                                                    EXTERNAL clause and 155

```cobol

```cobol

```cobol
      description 31                                       GLOBAL clause and 155
                                                           WRITE statement 461
```

```

```

L                                                    line advancing 460

```cobol

```cobol

```cobol
                                                     LINE/LINES, WRITE statement 460
```

```

```

LABEL RECORDS clause                                 LINES AT BOTTOM phrase 154

```cobol

```cobol

```cobol
      description 151                                LINES AT TOP phrase 154
                                                     Linkage Section
```

```

```

language                                                   called subprogram 228

```cobol

```cobol

```cobol
      considerations 25                                    data-item description entry 132
      name                                                 description 132
            as function-name 30                            format 129
            as system-name 30                              record-description entry 132
                                                           VALUE clause 220
```

```

```

LEADING phrase                                       LINKAGE TYPE clause 96

```cobol

```cobol

```cobol
      INSPECT statement 349                          literal
      SIGN clause 202                                      and arithmetic expressions 231
                                                           ASSIGN clause 106
```

```

```

LENGTH function 510                                        Boolean 34
LENGTH OF special register                                 character-string 34

```cobol

```cobol

```cobol
                                                           CLASS clause 89
      date-time 299                                        CODE-SET clause ALPHABET clause 87
      intrinsic functions and 299                          CURRENCY SIGN clause 92
```

```

```

LESS THAN OR EQUAL TO relational operator 237              floating-point rules for 40
LESS THAN symbol (<)                                       hexadecimal nonnumeric 38

```cobol

```cobol

```cobol
      relation condition 237                               mixed 38
```

```

```

level                                                      nonnumeric 37

```cobol

```cobol

```cobol
      01 item 134                                          nonnumeric operand comparison 242
      02-49 item 134                                       numeric 39
      66 item 136                                          specifying in SPECIAL-NAMES paragraph 86
      77 item 136                                          STOP statement 441
      88 item 136                                          VALUE clause 221
      indicator, definition of 133                   literals
```

```

```

level number                                               null-terminated 38

```cobol

```cobol

```cobol
      beginning in Area A or Area B 134              Local-Storage Section
      data levels in a record description entry 134        data-item description entry 131
      definition 133                                       description 131
      description 162                                      record-description entry 131
      FILLER phrase 163                              LOCALE OF special register 167
      must begin in Area A 45                        LOCALE phrase
      nonstructured records                                data description entry context 166
                                                           LOCALE OF special register and 167
            66 item 136                                    PICTURE clause and 180
            77 item 136                                    SPECIAL-NAMES context 98
            88 item 136                              LOCALE phrase, FORMAT clause 96
      rules for using in data description entry 162  LOCALE-DATE function 511
      structured records                             LOCALE-TIME function 511
            01 item 134                              locales
            02-49 item 134                                 format literals for 167
```

```

```

library-name                                               FORMAT OF special register 168

```cobol

```cobol

```cobol
      and library name 536                           locales, setting with SET statement 424
      COPY statement 536, 561                        locking records
      format 52
      rules 29                                                                                                  Index 657
```

```

```

LIKE clause

```cobol

```cobol

```cobol
      and Boolean data 162
```

```

```

locking records (continued)                     MOVE statement (continued)

```cobol

```cobol

```cobol
      and DELETE statement 310, 311                   elementary moves 358
      and REWRITE statement 408                       floating-point and 358
                                                      floating-point receiver 360
```

```

```

LOG function 512                                      format and description 356
LOG10 function 512                                    group moves 363
logical file 100                                      national receiver 361
logical operator                                      validity 362


```cobol

```cobol

```cobol
      complex condition 245                     multiple record processing, READ statement 394
      in evaluation of combined conditions 247  multiple results, arithmetic statements 258
      list of 245                               MULTIPLY statement
```

```

```

logical operators 20
logical record                                        common phrases 255

```cobol

```cobol

```cobol
      definition 133                                  floating-point and 365
      file data 133                                   format and description 364
      program data 133                          multivolume files
      record description entry and 133                READ statement 395
      RECORDS phrase 149                              WRITE statement 462
```

```

```

LOW-VALUE/LOW-VALUES figurative

```cobol

```cobol

```cobol
                                                N
            constant
      SPECIAL-NAMES paragraph 87                national
```

```

```

LOWER-CASE function 512                               data items 190

```cobol

```cobol

```cobol
                                                      literals
```

```

```

M                                                           basic 36

```cobol

```cobol

```cobol
                                                            hexadecimal 37
```

```

```

manuals, other 635                                    NATIONAL phrase 218
MAX function 513
MCH1202, and intermediate results 586           national characters
MEAN function 514                                     alignment rules 138
MEDIAN function 514                                   character-strings 27
MEMORY SIZE clause 81                                 data items 190
MERGE statement                                       literals 34

```cobol

```cobol

```cobol
                                                      mixed literals 38
      ASCENDING/DESCENDING KEY phrase 353             separators 41
      COLLATING SEQUENCE phrase 354                   SPACE/SPACES 31
      floating-point and 353
      format and description 352                national literal 36
      GIVING phrase 355                         NATIONAL-OF function 516
      OUTPUT PROCEDURE phrase 356               native character set 86
      then null 353                             native collating sequence 86
      USING phrase 354                          NATIVE phrase
```

```

```

MIDRANGE function 515
MIN function 515                                      CODE-SET clause
minus sign (-)                                        155

```cobol

```cobol

```cobol
      COBOL character 25                        negated simple condition
      editing sign control symbol 183, 184            description 246
      fixed insertion symbol 194                NEGATIVE 244
      floating insertion symbol 194, 196        nested IF statement 339
      insertion character 194                   nested IF structure, EVALUATE statement 328
      SIGN clause 202                           nested programs 61
      symbol in PICTURE clause 183, 184         NEXT SENTENCE phrase
```

```

```

mixed literal 38                                      IF statement 339
mnemonic-name                                         SEARCH statement 413

```cobol

```cobol

```cobol
      ACCEPT statement 263                      NLSSORT phrase 86
      as qualifier of UPSI condition-names 85   NO LOCK phrase
      DISPLAY statement 314, 323                      and DELETE statement 310, 311
      SET statement 420                               and REWRITE statement 408
      SPECIAL-NAMES paragraph 85                      READ statement 388
      WRITE statement 460                             START statement 435
```

```

```

MOD function 516                                NO REWIND phrase, OPEN statement 367
MOVE statement                                  nonnumeric

```cobol

```cobol

```cobol
      Boolean receiver 360                            null-terminated 38
      CORRESPONDING phrase 357                  nonnumeric literal
      Date-time receiver 360                          characters valid in 37
      DBCS receiver 361                               hexadecimal 38
      de-editing 359                                  mixed SBCS and DBCS characters 38
                                                nonnumeric operands, comparing 242
```

```

```

NOT AT END phrase                          O

```cobol

```cobol

```cobol
      RETURN statement 405
                                           OBJECT-COMPUTER paragraph
```

```

```

NOT INVALID KEY phrase                           description and format 81

```cobol

```cobol

```cobol
      REWRITE statement 406                      MEMORY SIZE clause 81
      START statement 437, 438                   PROGRAM COLLATING SEQUENCE clause 82
      WRITE statement 464
                                           objects in EVALUATE statement 331
```

```

```

NOT ON EXCEPTION phrase                    obsolete elements 22

```cobol

```cobol

```cobol
      CALL statement 301                   OCCURS clause
      XML GENERATE statement 474
      XML PARSE statement 479                    ASCENDING/DESCENDING KEY phrase 175
                                                 description 172
```

```

```

NOT ON OVERFLOW phrase                           floating-point and 173

```cobol

```cobol

```cobol
      STRING statement 444                       format
      UNSTRING statement 453
                                                       fixed-length tables 175
```

```

```

NOT ON SIZE ERROR phrase                               variable-length tables 177

```cobol

```cobol

```cobol
      ADD statement 287                          INDEXED BY phrase 176
      DIVIDE statement 327                 OCCURS DEPENDING ON (ODO) clause
      general description 256                    complex 177, 629
      MULTIPLY statement 365                     description 177
      SUBTRACT statement 449                     format 177
                                                 object of 178
```

```

```

NULL                                             REDEFINES clause and 178

```cobol

```cobol

```cobol
      figurative constant 32                     restrictions 179
                                                 SEARCH statement and 178
```

```

```

null block branch, CONTINUE statement 309        subject of 178
null value 224                                   subscripting 180
null values                                OFF phrase, SET statement 420

```cobol

```cobol

```cobol
                                           ON EXCEPTION phrase
      COPY DDS statement 546                     CALL statement 300
      DELETE statement 312                       XML GENERATE statement 474
      MERGE statement 353                        XML PARSE statement 478
      READ statement 383, 390              ON OVERFLOW phrase
      REWRITE statement 406                      CALL statement 301
      SORT statement 428                         STRING statement 444
      START statement 437                        UNSTRING statement 453
      WRITE (Format 1) statement 461       ON phrase, SET statement 420
      WRITE (Format 2) statement 464       ON SIZE ERROR phrase
```

```

```

null-capable fields                              ADD statement 287

```cobol

```cobol

```cobol
      COPY DDS statement 546                     arithmetic statements 256
      DELETE statement 312                       COMPUTE statement 309
      MERGE statement 353                        DIVIDE statement 327
      OPEN statement 368                         MULTIPLY statement 365
      READ statement 383, 390                    SUBTRACT statement 449
      REWRITE statement 406                      with exponential expression 256
      SORT statement 428                   OPEN statement
      START statement 437                        availability of a file 373
      WRITE (Format 1) statement 461             EXTEND phrase 370
      WRITE (Format 2) statement 464             file positioning 370
```

```

```

null-terminated nonnumeric literal 38            indexed files 366
numerals, in COBOL character set 25              LINAGE-COUNTER and 155
numerals, numeric literal 39                     null-capable fields 368
numeric                                          phrases 366

```cobol

```cobol

```cobol
      class and category 136                     programming notes 372
      edited item                                relative files 366
                                                 sequential files 370
            alignment rules 138                  system dependencies 373
            editing signs 139                    tape file 370
            elementary move rules 359            validity 367
            INSPECT statement 346          OPEN-FEEDBACK 84, 267
      item                                 operands
            and performance 183                  comparison of nonnumeric 242
            signed 188                           comparison of numeric 242
            unsigned 188                         composite of 257
      literal 39                                 evaluation of 57
```

```

```

numeric arguments 488
numeric operands, comparing 242                                                                       Index 659
NUMVAL function 517
NUMVAL-C function 518
operands (continued)                            PERFORM statement (continued)

```cobol

```cobol

```cobol
      overlapping 256                                 format and description 373
                                                      GO TO statement 375
```

```

```

operation of XML GENERATE statement 475               in-line 374
operational descriptors 97, 296                       out-of-line 374
operational sign                                      TIMES phrase 375

```cobol

```cobol

```cobol
                                                      VARYING phrase
      algebraic, description of 139                         more than three identifiers 383
      SIGN clause and 139                                   one identifier 378
      USAGE clause and 139                                  three identifiers 381
```

```

```

optional files                                              two identifiers 379

```cobol

```cobol

```cobol
      AT END condition 368
```

```

```

OPTIONAL phrase 105                             performance
optional word 31                                      and buffering of DISPLAY statements 281
ORD function 519                                      and COMP-3 (packed decimal) items 212
ORD-MAX function 520                                  and S in PICTURE clause 183
ORD-MIN function 520
order of entries                                period (.)

```cobol

```cobol

```cobol
      clauses in FILE-CONTROL paragraph 101           actual decimal point 193
      FILE-CONTROL entry 101                          DECIMAL-POINT IS COMMA clause 183, 184
      I-O-CONTROL paragraph 121                       insertion character 193
      Identification Division 73                      separator, rules for using 42
```

```

```

order of evaluation in combined conditions 248        symbol in PICTURE clause 183, 184, 187
out-of-line PERFORM statement 374
OUTPUT phrase                                   PGR, calling 302

```cobol

```cobol

```cobol
      USE statement 565                         phrase, definition 44
```

```

```

OUTPUT PROCEDURE phrase                         physical file 99

```cobol

```cobol

```cobol
      MERGE statement 356                       physical record
      RETURN statement 404
      SORT statement 434                              BLOCK CONTAINS clause 148
```

```

```

OVERFLOW phrase                                       definition 133

```cobol

```cobol

```cobol
      STRING statement 444                            file data 133
      UNSTRING statement 453                          file description entry and 133
```

```

```

overlapping operands                                  RECORDS phrase 149

```cobol

```cobol

```cobol
      invalid 256                               PICTURE clause
                                                      and class condition 234
```

```

```

P                                                     character-string 40

```cobol

```cobol

```cobol
                                                      computational items and 211
```

```

```

P                                                     CURRENCY SIGN clause 92

```cobol

```cobol

```cobol
      symbol in PICTURE clause 182, 186               data categories in 187
                                                      DECIMAL-POINT IS COMMA clause 93, 180
```

```

```

packed decimal items                                  description 180

```cobol

```cobol

```cobol
      and performance 212                             editing 191
                                                      editing rules, floating-point 191
```

```

```

PACKED-DECIMAL phrase in USAGE clause 211             floating-point and 181, 191
PADDING CHARACTER clause 110                          format 180
page eject 47                                         sequence of symbols 184, 186
page size, LINAGE clause specifies 153                symbols used in 181
paragraph                                             USAGE clause and 181

```cobol

```cobol

```cobol
                                                PIP data area 268
      description 43, 230                       plus (+)
      header, specification of 45                     editing sign control symbol 183, 184
      name                                            fixed insertion symbol 194
                                                      floating insertion symbol 194, 196
            description 230                           insertion character 196
            specification of 45                       SIGN clause 202
      termination, EXIT statement 333                 symbol in PICTURE clause 186
```

```

```

parentheses                                           use in PICTURE character-string 186

```cobol

```cobol

```cobol
      combined conditions, use 247              pointer alignment
      in arithmetic expressions 232                   definition 218
      separators, rules for using 42            pointer data item
```

```

```

PARMS function 520                                    defined with USAGE clause 218
PERFORM statement                                     definition 218

```cobol

```cobol

```cobol
      coding example 378                              SET statement 421
      conditional 376                           POINTER phrase
      END-PERFORM phrase 374                          STRING statement 444
      EVALUATE statement 328                          UNSTRING statement 453
      execution sequences 457                   pointers
      EXIT statement 333
      floating-point and 377
```

```

```

pointers (continued)                                   Q

```cobol

```cobol

```cobol
      in conditional expressions 238
                                                       qualification 50
```

```

```

POSITIVE 244                                           qualifier 50
PRESENT-VALUE function 521                             quotation mark (") character
Presentation Graphics Routines (PGR), calling 302
procedure                                                    as a separator 42

```cobol

```cobol

```cobol
                                                             nonnumeric literal and 46
      description 230                                  QUOTE/QUOTES figurative constant 32
```

```

```

Procedure Division

```cobol

```cobol

```cobol
                                                       R
      coding example 226
      declarative procedures 229                       random access mode                             437,  461,  464,
      description 225                                        data organization and 114
      format 225                                             DELETE statement 310
      organization of 225                                    description 114
      punctuation in 42                                      READ statement 384
      statements 262
      structure of 225                                 RANDOM function 521
```

```

```

Procedure Division header 227                          range errors and reference modification 57
procedure-name                                         RANGE function 522

```cobol

```cobol

```cobol
      GO TO statement 337                              READ statement
      MERGE statement 356
      PERFORM statement 374                                  duplicate keys 393
      SORT statement 432                                     dynamic access mode 384
```

```

```

procedure-pointer CALL 301                                   end of volume 393
procedure-pointer data item                                  floating-point and 388

```cobol

```cobol

```cobol
      SET statement 422                                      format and description 383
```

```

```

PROCESS statement 621                                        FORMAT phrase 398
PROCESSING PROCEDURE phrase, in XML PARSE 478                INTO identifier phrase 260
PROGRAM COLLATING SEQUENCE clause                            INVALID KEY phrase 260

```cobol

```cobol

```cobol
      ALPHABET clause 86                                     invited program devices 397
      COLLATING SEQUENCE phrase 82                           multiple record processing 394
      SPECIAL-NAMES paragraph and 82                         multivolume files 395
```

```

```

Program Initialization Parameters (PIP) data area 268        NEXT RECORD phrase 387
program name 74                                              NO LOCK phrase 388
PROGRAM STATUS clause 98                                     null-capable fields 312, 383, 390, 406,
program termination 302                                      546
PROGRAM-ID paragraph                                         record format 389

```cobol

```cobol

```cobol
      description 74                                         RECORD phrase 387
      format 73                                              sequential access mode 384
```

```

```

programming notes                                            transaction files

```cobol

```cobol

```cobol
      ACCEPT statement 263
      altered GO TO statement 290                                  nonsubfile 395
      arithmetic statements 258                                    subfile 399
      data manipulation statements 442, 450                        subfile control record format 396
      DELETE statement 310                             receiving field
      EXCEPTION/ERROR procedures 566                         COMPUTE statement 308
      OPEN statement 372                                     multiple results rules 258
      PERFORM statement 375                                  SET statement 418
      STRING statement 442                                   STRING statement 444
      UNSTRING statement 450                                 UNSTRING statement 452
```

```

```

programming structures                                 receiving item

```cobol

```cobol

```cobol
      DO-WHILE and DO-UNTIL                                  MOVE statement 356
      376                                              record
      STOP statement 440                                     area description 149
```

```

```

pseudo-text                                                  elementary items 134

```cobol

```cobol

```cobol
      COPY statement 538                                     fixed length 148
      delimiter 42                                           key in indexed file
      reference format 46, 48                                      DELETE statement uses 310
      REPLACE statement 562                                  logical, definition of 133
```

```

```

publications 635                                             physical, definition of 133
punctuation 20                                         record blocking 368, 369, 371
punctuation character                                  RECORD clause

```cobol

```cobol

```cobol
      defined as separator 41                                description 149
      rules for use 42                                       format 149
      within numeric literals 37                       record description entry
                                                             definition 130

                                                                                                            Index 661
```

```

```

record description entry (continued)                  relative organization

```cobol

```cobol

```cobol
      levels of data 134                                    access modes allowed 114
      logical record 133                                    description 112
```

```

```

RECORD KEY clause                                     RELEASE statement

```cobol

```cobol

```cobol
      description 115                                       floating-point and 403
      floating-point and 116
      variable-length items 117                       REM function 522
                                                      REMAINDER phrase of DIVIDE statement 327
```

```

```

record locking                                        RENAMES clause

```cobol

```cobol

```cobol
      and DELETE statement 310, 311
      and REWRITE statement 408                             CORRESPONDING phrase 254
                                                            date-time and 200
```

```

```

RECORD phrase, READ statement 387                           description and format 199
RECORDS phrase                                              floating-point and 200

```cobol

```cobol

```cobol
                                                            INITIALIZE statement 341
      BLOCK CONTAINS clause 149                             level 66 item 136, 199
      RERUN clause 123                                      PICTURE clause 180
```

```

```

RECURSIVE clause 75                                   REPLACE Statement
RECURSIVE Clause                                            description 562

```cobol

```cobol

```cobol
      description 75                                        format 562
```

```

```

REDEFINES clause                                      replacement editing 196

```cobol

```cobol

```cobol
      description 196                                 replacement rules for COPY statement 540
      examples of 199                                 replacement rules for library-text 536
      format 196                                      REPLACING phrase
      general considerations 198                            COPY statement 537
      OCCURS clause restriction 197                         floating-point and 342
      redefined items and 197                               INITIALIZE statement 342
      SYNCHRONIZED clause and 205                           INSPECT statement 345
      undefined results 199                           REPLACING, in Format 2 COPY 556
      VALUE clause and 198                            RERUN clause
```

```

```

redefinition of formats 553                                 description 123
redefinition, group level name 549                          RECORDS phrase 123
redefinition, implicit 146                            RESERVE clause
reference format 44                                         description 108
reference modification                                reserved word

```cobol

```cobol

```cobol
      date-time data items 56                               description 31
      description 55                                        in the ILE COBOL language 599
      evaluation of operands 57                       reserved words
      functions and 56                                      intrinsic functions and 599
      operands, evaluation of 57                      result field
      range errors 57                                       GIVING phrase 255
      restrictions 57                                       NOT ON SIZE ERROR phrase 256
```

```

```

reference-modifier                                          ON SIZE ERROR phrase 256

```cobol

```cobol

```cobol
      ALL Subscripting 490                                  ROUNDED phrase 255
```

```

```

relation character                                    return codes 611

```cobol

```cobol

```cobol
      INSPECT statement 349                           RETURN statement
```

```

```

relation condition                                          AT END phrase 404

```cobol

```cobol

```cobol
      abbreviated combined 248                              description and format 403
      COPY statement 537                                    floating-point and 404
      description 237                                 RETURN-CODE special register
      INITIALIZE statement 340                              intrinsic functions and 442
      OCCURS clause and 175                           reusing records 407
```

```

```

relational operator                                   REVERSE function 523

```cobol

```cobol

```cobol
      in abbreviated combined relation condition 249  REVERSED phrase, OPEN statement 370
      list of 31                                      REWRITE statement
      meaning of each 237                                   description and format 405
      relation condition use 237                            floating-point and 406
```

```

```

relative files                                              FORMAT phrase 406

```cobol

```cobol

```cobol
      access modes allowed 114                              FROM identifier phrase 260
      OPEN statement 366                                    inhibition of 405
      organization 112                                      INVALID KEY condition 407
      RELATIVE KEY clause 114, 118                          INVALID KEY phrase 406
      REWRITE statement 407, 408                            transaction (subfile) 408
      START statement 440                             ROLLBACK statement
      WRITE statement 462                                   description 410
```

```

```

RELATIVE KEY clause                                         format 410

```cobol

```cobol

```cobol
      description 118
```

```

```

ROUNDED phrase                                    sending field

```cobol

```cobol

```cobol
      ADD statement 287                                 SET statement 418
      COMPUTE statement 309                             STRING statement 443
      description 255                                   UNSTRING statement 451
      DIVIDE statement 327
      MULTIPLY statement 365                      sending item
      size error checking and 256                       MOVE statement 356
      SUBTRACT statement 449
                                                  sentence
```

```

```

Rules for Usage 487                                     COBOL, definition 44
run unit                                                description 230


```cobol

```cobol

```cobol
      termination                                 SEPARATE CHARACTER phrase of SIGN clause 202
            CANCEL statement 305                  separate sign, class condition 234
                                                  separator
```

```

```

S

```cobol

```cobol

```cobol
                                                        description 41
```

```

```

S                                                       list of 41

```cobol

```cobol

```cobol
      symbol in PICTURE clause                          VALUE clause 223
            and performance 183                   sequence number area (cols. 1-6) 44
                                                  sequential access mode
```

```

```

SAME RECORD AREA clause                                 data organization and 114

```cobol

```cobol

```cobol
      description 124                                   DELETE statement 310
                                                        description 114
```

```

```

SAME SORT AREA clause                                   REWRITE statement 407

```cobol

```cobol

```cobol
      description 125                             sequential files
                                                        access mode allowed 114
```

```

```

SAME SORT-MERGE AREA clause                             CLOSE statement 305

```cobol

```cobol

```cobol
      description 125                                   file description entry 140
                                                        OPEN statement 366
```

```

```

SBCS, Character String 26                               organization 112
scope terminator                                        REWRITE statement 407

```cobol

```cobol

```cobol
                                                        SELECT OPTIONAL clause 105
      explicit 253                                      WRITE statement 458
      implicit 253                                sequential organization
```

```

```

SEARCH statement                                        access mode allowed 114

```cobol

```cobol

```cobol
      ASCENDING/DESCENDING KEY phrase 175               description 112
      AT END phrase 412                                 LINAGE clause 153
      binary search 415                                 SELECT OPTIONAL clause 105
      coding example 416                          serial search
      description and format 411                        PERFORM statement 376
      floating-point and 412, 415                 SET statement
      serial search 413                                 Adjusting Pointers 423
      SET statement 412                                 description and format 418
      USAGE IS INDEX clause 217                         DOWN BY phrase 419, 423
      VARYING phrase 413                                floating-point and 418, 420, 421
      WHEN phrase 412                                   IN LIBRARY phrase 423, 426
```

```

```

section                                                 index data item values assigned 217

```cobol

```cobol

```cobol
      description 43, 230                               locales, setting 424
      header                                            OFF phrase 420
                                                        ON phrase 420
            description 230                             pointer data item 421
            specification of 45                         procedure-pointer data item 422
      name                                              SEARCH statement 419
            as a qualifier, rules 52                    TO phrase 418
            description 230                             TO TRUE phrase 421
            in EXCEPTION/ERROR declarative 565          UP BY phrase 419, 423
```

```

```

SECURITY paragraph                                      USAGE IS INDEX clause 217

```cobol

```cobol

```cobol
      description 76                              sharing data 169
      format 73                                   sharing files 63
```

```

```

SEGMENT-LIMIT clause 82                           SI attribute 108
segment-number 82                                 SIGN clause
SELECT clause                                           description and format 201

```cobol

```cobol

```cobol
      ASSIGN clause and 105                             floating-point and 202
      description 105                                   operational sign 201
      specifying a file name 105                        PICTURE clause and 201
```

```

```

SELECT OPTIONAL clause                            sign condition 244

```cobol

```cobol

```cobol
      description 105                             sign condition, floating-point and 244
      specification for sequential I-O files 105
```

```

```

selection objects in EVALUATE statement 331                                                                  Index 663
selection subjects in EVALUATE statement 331
semicolon separator, rules for using 42
sign in PICTURE clause                     Sort/Merge file statement phrases (continued)

```cobol

```cobol

```cobol
      and performance 183                        GIVING phrase 355
                                                 OUTPUT PROCEDURE phrase 356
```

```

```

SIGN IS SEPARATE clause                          USING phrase 354

```cobol

```cobol

```cobol
      CODE-SET clause and
      155                                  source program
      description 202                            library, COPY statement 536
                                                 library, programming notes 541
```

```

```

signed                                           standard COBOL reference format 44

```cobol

```cobol

```cobol
      data categories 139
      numeric item, definition 188         SOURCE-COMPUTER paragraph
      numeric item, INSPECT statement 346        description and format 80
      operational signs 139                      SOURCE-COMPUTER paragraph 80
                                                 WITH DEBUGGING MODE clause 80
```

```

```

simple condition

```cobol

```cobol

```cobol
      combined 246                         space separator 42
      description and types 233            SPACE/SPACES figurative constant 31
      negated 246                          special insertion editing 193
                                           special register
```

```

```

simple insertion editing 192
SIN function 523                                 ADDRESS OF 33
size-error condition 256                         arithmetic operator 31
skip to next page 47                             DB-FORMAT-NAME 33, 262
SKIP1/2/3 statement 564                          DEBUG-ITEM 33
slash (/)                                        description of use 33

```cobol

```cobol

```cobol
                                                 FORMAT OF 168
      comment line 47                            functions and 33
      insertion character 193                    LENGTH OF 299
      symbol in PICTURE clause 183, 186          LINAGE-COUNTER 155
```

```

```

Sort File Description (SD) entry                 LOCALE OF 167

```cobol

```cobol

```cobol
      data division 146                          relational operator 31
      DATA RECORDS clause 152                    RETURN-CODE 442
      description 139, 146                       SORT-RETURN 356
      EXTERNAL clause 146                        WHEN-COMPILED 363
      GLOBAL clause 148                    SPECIAL-NAMES paragraph
      level indicator 133                        ACCEPT statement 263
      RECORD clause 149                          ALPHABET clause 85
```

```

```

SORT statement                                   CLASS clause 88

```cobol

```cobol

```cobol
      ASCENDING KEY phrase                       CONSOLE IS CRT clause 89
                                                 CRT STATUS clause 90
            format 1 429                         CURRENCY SIGN clause 91
            format 2 430                         CURSOR clause 93
      COLLATING SEQUENCE phrase 432              DECIMAL-POINT IS COMMA clause 93
      DESCENDING KEY phrase                      description 82
            format 1 429                         DISPLAY statement 314, 323
            format 2 430                         example 85
      description and format 426                 format 82
      DUPLICATES phrase                          FORMAT clause 93
            format 1 431                         LINKAGE TYPE clause 96
            format 2 432                         LOCALE clause 98
      floating-point and 429                     mnemonic names 85
      GIVING phrase 433                          phrases 86
      INPUT PROCEDURE phrase 432                 WRITE statement 460
      null-capable fields 428              SQRT function 523
      OUTPUT PROCEDURE phrase 434          standard alignment rules
      Table SORT 426                             date-time data items 138
      USING phrase 432                           JUSTIFIED clause 170
```

```

```

SORT-RETURN special register 356           standard COBOL format 44
Sort/Merge feature                         standard data format 139

```cobol

```cobol

```cobol
      MERGE Statement 352                  STANDARD-1 phrase
      OUTPUT PROCEDURE phrase 356                ASCII-encoded file specification 155
      RELEASE statement 403                      CODE-SET clause 155
      RETURN statement 403                 STANDARD-2 phrase 86
      SAME SORT AREA clause 125            STANDARD-DEVIATION function 524
      SAME SORT-MERGE AREA clause 125      START statement
      SORT statement 426                         description and format 434
      SORT-RETURN special register 356           floating-point and 436
```

```

```

Sort/Merge file statement phrases                FORMAT phrase 436

```cobol

```cobol

```cobol
      ASCENDING/DESCENDING KEY phrase 353
      COLLATING SEQUENCE phrase 354
```

```

```

START statement (continued)                       subscripting (continued)

```cobol

```cobol

```cobol
      indexed file 438                                  restrictions 55, 180
      INVALID KEY phrase 260, 437
      KEY phrase 440                              SUBSTITUTE phrase
      NO LOCK phrase 435                                COPY statement 545
      relative file 440
      status key considerations 436, 440          substitution field of INSPECT REPLACING 349
                                                  substring 55
```

```

```

STARTING Phrase                                   SUBTRACT statement

```cobol

```cobol

```cobol
      description 467
                                                        common phrases 254
```

```

```

statement                                               description and format 447

```cobol

```cobol

```cobol
      categories of 250                                 floating-point and 449
      conditional 252                             SUBTRACT-DURATION function 524
      data manipulation 259                       SUM function 526
      delimited scope 252                         SUPPRESS phrase 537
      description 44, 230                         suppressing output 535, 537
      imperative 250                              suppression editing 196
      input-output 259                            suspension of program
      operations 254                                    and DISPLAY statement 316
      procedure branching 262                     switch-status condition 245
                                                  symbol
```

```

```

status key                                              PICTURE clause 181

```cobol

```cobol

```cobol
      file processing                                   sequence in PICTURE clause 184
            common processing facility 259              sequence in PICTURE clause with LOCALE phrase 186
            EXCEPTION/ERROR procedures check 566  SYNCHRONIZED clause
      values 612                                        date-time and 204
                                                        description and format 202
```

```

```

STOP RUN statement 441                                  elementary item 205
STOP statement                                          floating-point and 204

```cobol

```cobol

```cobol
                                                        REDEFINES clause and 205
      floating-point and 441                            VALUE clause and 220
```

```

```

storage                                           system considerations, subprogram linkage

```cobol

```cobol

```cobol
                                                        CALL statement 291
      auxiliary 607                                     CANCEL statement 303
      MEMORY SIZE clause 81                       system information transfer
      REDEFINES clause 196                              ACCEPT statement 265
```

```

```

storage layout of table, example 174                    floating-point and 265
storage manipulation statements                         YYYYDDD phrase 265

```cobol

```cobol

```cobol
      ALLOCATE 287                                      YYYYMMDD phrase 265
      FREE 336                                    system-independent binary items 213
```

```

```

STRING statement                                  system-name

```cobol

```cobol

```cobol
      description and format 442                        computer-name 80, 81
      execution of 445                                  description 30
      floating-point and 443, 444                       OBJECT-COMPUTER paragraph 81
      intrinsic functions and 445                       SOURCE-COMPUTER paragraph 80
```

```

```

structure of the COBOL language 25                SYSTEM-SHUTDOWN as function-name 85
structured programming

```cobol

```cobol

```cobol
      DO-WHILE and DO-UNTIL                       T
      376
```

```

```

structures                                        table handling considerations 173

```cobol

```cobol

```cobol
      data field 549                              table layout, example 174
      format (record) level 549                   table references
      indicator 550, 551
```

```

```

subjects in EVALUATE statement 331                      restrictions 180
subprogram                                              subscripting 180

```cobol

```cobol

```cobol
      termination                                 table, definition 173
                                                  TALLYING phrase
            CANCEL statement 305                        INSPECT statement 349
            EXIT PROGRAM statement 334                  UNSTRING statement 453
            GOBACK statement 336                  TAN function 526
```

```

```

subprogram linkage                                TERMINAL phrase

```cobol

```cobol

```cobol
      CALL statement 291                                description 467
      CANCEL statement 303                              with WRITE SUBFILE, description 470
```

```

```

subscript 180                                           with WRITE SUBFILE, format 470
subscripting                                      termination of execution

```cobol

```cobol

```cobol
      ALL 53                                            EXIT PARAGRAPH statement 335
      definition and format 180                         EXIT PERFORM statement 335
      INDEXED BY phrase of OCCURS clause 176
      MOVE statement evaluation 357                                                                          Index 665
      OCCURS clause specification 172
```

```

```

termination of execution (continued)     TYPE clause (continued)

```cobol

```cobol

```cobol
      EXIT PROGRAM statement 334               JUSTIFIED clause and 170
      EXIT SECTION statement 335               LIKE clause and 172
      GOBACK statement 336                     OCCURS clause and 200
      STOP RUN statement 441                   PICTURE clause and 180, 181
      STRING statement 442                     record description entry and 146
                                               REDEFINES clause and 197, 198
```

```

```

terminators, scope 253                         SIGN clause and 202
TEST-DATE-TIME function 526                    USAGE clause and 210
text words 25, 537                             VALUE clause and 221
text-name 536, 561
THROUGH (THRU) phrase                    TYPEDEF clause

```cobol

```cobol

```cobol
                                               description 207
      ALPHABET clause 87                       level-01 entries and 134
      CLASS clause 89
      EVALUATE statement 331             types of data
      MERGE Statement 352                      file data 133
      PERFORM statement 374                    program data 133
      RENAMES clause 199
      SORT statement 426                 U
      VALUE clause 222
```

```

```

TIME 93, 165, 267                        unary operator 232
time fields 554                          unconditional GO TO statement 337
TIMES phrase of PERFORM statement 375    underscores, removed from end of field name 544
TIMESTAMP 165                            underscores, translated to hyphens 544
timestamp fields, COPY DDS 554           uniqueness of reference 48
TIMFMT DDS keyword 167                   unsigned numeric item, definition 188
TIMFMT keyword 548                       UNSTRING statement
TITLE statement 564
TO phrase, SET statement 418                   description and format 450
TO TRUE phrase, SET statement 421              execution 453
transfer of control                            floating-point and 452

```cobol

```cobol

```cobol
      explicit 66                              receiving field 452
      GO TO statement 337                      sending field 451
      IF statement 339                   UP BY phrase, SET statement 419, 423
      implicit 66                        UPON phrase, DISPLAY 314, 323
      PERFORM statement 373              UPPER-CASE function 530
      UNSTRING statement 450             UPSI-0 through UPSI-7 as function-names 84
      XML PARSE statement 477            UPSI-0 through UPSI-7, program switches
```

```

```

transfer of data                               and SET statement 420

```cobol

```cobol

```cobol
      ACCEPT statement 262                     and switch-status condition 245
      MOVE statement 356                       condition-name 85
```

```

```

TRIM function 528                              processing special conditions 85
TRIML function 529                             SPECIAL-NAMES paragraph 84
trimming of generated XML data 476             SPECIAL-NAMES paragraph coding example 85
TRIMR function 529                             values 84
truncation of data                       USAGE clause

```cobol

```cobol

```cobol
      arithmetic item 139                      BINARY phrase 211
      elementary moves 358                     CODE-SET clause and 155
      JUSTIFIED clause 170                     COMPUTATIONAL phrase 212
      ROUNDED phrase 255                       COMPUTATIONAL-1 phrase 156, 171
```

```

```

truth value                                    COMPUTATIONAL-2 phrase 156, 171

```cobol

```cobol

```cobol
      complex conditions 245                   COMPUTATIONAL-3 phrase 212
      EVALUATE statement 332                   COMPUTATIONAL-4 phrase 213
      IF statement 338                         COMPUTATIONAL-5 phrase 213
      of complex condition 245                 DISPLAY phrase 213
      sign condition 245                       DISPLAY-1 phrase 217
      with conditional statement 252           elementary item size 139
```

```

```

twos complement form 216                       floating-point and 211, 216
TYPE clause                                    INDEX phrase 217

```cobol

```cobol

```cobol
      DATA RECORDS clause and 153              NATIONAL phrase 218
      description 207                          operational signs and 139
      EXTERNAL clause and 147                  PACKED-DECIMAL phrase 211
      FORMAT clause and 166                    PICTURE clause and 181
      GLOBAL clause and 148, 169               POINTER phrase 218
      group items and 134                      PROCEDURE-POINTER phrase 219
                                               VALUE clause and 220
```

```

```

USAGE DISPLAY                                    WITH POINTER phrase (continued)

```cobol

```cobol

```cobol
      class condition identifier 233                   UNSTRING statement 453
      STRING statement and 443
                                                 Working-Storage Section
```

```

```

USAGE IS clause                                        data-item description entry 131

```cobol

```cobol

```cobol
      COMPUTATIONAL-1 phrase 176                       description 131
      COMPUTATIONAL-2 phrase 176                       format 129
                                                       record-description entry 131
```

```

```

USAGE IS POINTER 218
USE statement                                    WRITE statement

```cobol

```cobol

```cobol
                                                       AFTER ADVANCING 460
      and standard error handling 566                  BEFORE ADVANCING 460
      description 565                                  description and format 457
```

```

```

User Programmable Status Indicator Switch 85           END-OF-PAGE phrase 461
user-defined word                                      END-OF-PAGE/EOP 461

```cobol

```cobol

```cobol
      types of 29                                      floating-point and 459, 463
```

```

```

USING phrase                                           FORMAT phrase 465, 466

```cobol

```cobol

```cobol
      in Procedure Division header 227                 FORMATFILE 465
      MERGE statement 354                              FROM identifier phrase 260
      SORT statement 432                               indexed files 462
      subprogram linkage 227                           INDICATORS phrase 468, 470
```

```

```

using REPLACING in Format 2 COPY 556                   inhibition of 458
UTF8STRING function 531                                INVALID KEY phrase 464

```cobol

```cobol

```cobol
                                                       mnemonic-name in 84
```

```

```

V                                                      relative files 462

```cobol

```cobol

```cobol
                                                       ROLLING phrase 467
```

```

```

V                                                      sequential files 458

```cobol

```cobol

```cobol
      symbol in PICTURE clause 183, 187                STARTING phrase 467
                                                       transaction
```

```

```

VALUE clause                                                 nonsubfile 466

```cobol

```cobol

```cobol
      condition-name 222                                     subfile 469
      description 220
      floating-point and 221, 223                X
      format 220
      level 88 item 136                          X
      Linkage Section and 132                          symbol in PICTURE clause 183, 186
      null value 224
      rules for condition-name values 223        XML GENERATE statement
      rules for literal values 221                     element name formation 476
                                                       exception event 474
```

```

```

VALUE OF clause                                        format conversion 475

```cobol

```cobol

```cobol
      floating-point and 152                           operation 475
                                                       trimming 476
```

```

```

VALUE phrase

```cobol

```cobol

```cobol
      INITIALIZE statement 342                   XML PARSE statement
                                                       CCSIDs supported 480
```

```

```

variable-length fields                                 control flow 479

```cobol

```cobol

```cobol
      record keys 117                                  exception event 478
                                                       processing procedure 480
```

```

```

variable-length tables 177
VARIANCE function 531                            XML-CODE special register
VARYING phrase                                         use in XML GENERATE 474

```cobol

```cobol

```cobol
                                                       use in XML PARSE 478
      PERFORM statement 376
      SEARCH statement 413                       XML-EVENT special register 479
                                                 XML-NTEXT special register 479
```

```

```

W                                                XML-TEXT special register 479

WHEN phrase                                      Y

```cobol

```cobol

```cobol
      EVALUATE statement 331
      SEARCH statement 412                       YEAR-TO-YYYY function 532
                                                 YYYYDDD 266
```

```

```

WHEN-COMPILED function 532                       YYYYDDD phrase 265
WHEN-COMPILED special register 363               YYYYMMDD 266
WITH DEBUGGING MODE clause 80                    YYYYMMDD phrase 265
WITH DUPLICATES phrase, SORT statement 431, 432
WITH FOOTING phrase 153                          Z
WITH NO LOCK phrase

```cobol

```cobol

```cobol
                                                 Z
      and DELETE statement 310
      READ statement 388
      START statement 435
```

```

```

WITH POINTER phrase

```cobol

```cobol

```cobol
      STRING statement 444

                                                                                          Index 667
```

```

```

Z (continued)

```cobol

```cobol

```cobol
      insertion character 196
      symbol in PICTURE clause 183, 186
```

```

```

zero

```cobol

```cobol

```cobol
      filling, elementary moves 358
      suppression and replacement editing 196
```

```

```

ZERO in sign condition 244
ZERO/ZEROS/ZEROES figurative constant 31

IBM

Product Number: 5770-WDS

SC09-2539-10