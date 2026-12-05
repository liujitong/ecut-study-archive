#include "Basedata.h"
#include "Symbol.h"
#include <conio.h>
#include <string.h>
#include <ctype.h>

char* WORD[WORDLEN] = { "BEGIN", "CALL", "CONST", "DO", "END", "IF", "ODD", "PROCEDURE",
                      "READ", "THEN", "VAR", "WHILE", "WRITE" };
SYMBOL WSYM[WORDLEN] = { BEGINSYM, CALLSYM, CONSTSYM, DOSYM, ENDSYM, IFSYM, ODDSYM,
                       PROCSYM, READSYM, THENSYM, VARSYM, WHILESYM, WRITESYM };
char* SNAME[SYMBOLNUM] = { "NOL", "IDENT", "NUMBER", "PLUS", "MINUS", "TIMES", "SLASH",
                         "ODDSYM", "EQL", "NEQ", "LSS", "LEQ", "GTR", "GEQ", "LPAREN",
                         "RPAREN", "COMMA", "SEMICOLON", "PERIOD", "BECOMES", "BEGINSYM",
                         "ENDSYM", "IFSYM", "THENSYM", "WHILESYM", "WRITESYM", "READSYM",
                         "DOSYM", "CALLSYM", "CONSTSYM", "VARSYM", "PROCSYM" };

SYMBOL sym;
char token[MAXIDLEN + 1];
int num;
char ch;
int col = 1, row = 1;
int k;
int flag;
FILE* yyin, * yyout;

int Reserve(void) {
    char temp[MAXIDLEN + 1];
    for (int i = 0; token[i]; i++) {
        temp[i] = toupper(token[i]);
    }
    temp[strlen(token)] = '\0';

    for (int i = 0; i < WORDLEN; i++) {
        if (strcmp(WORD[i], temp) == 0) return i;
    }
    return -1;
}

int Getsym(void) {
    return yylex();
}

void MyError(void) {
    fprintf(yyout, "Error at row: %d, col: %d\n", row, col);
}