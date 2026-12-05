#pragma once
#include <stdio.h>
#include <stdlib.h>

#define WORDLEN     13
#define MAXIDLEN    50
#define SYMBOLNUM   32

typedef enum SYMBOL {
    NOL, IDENT, NUMBER, PLUS, MINUS, TIMES, SLASH,
    ODDSYM, EQL, NEQ, LSS, LEQ, GTR, GEQ, LPAREN,
    RPAREN, COMMA, SEMICOLON, PERIOD, BECOMES,
    BEGINSYM, ENDSYM, IFSYM, THENSYM, WHILESYM,
    WRITESYM, READSYM, DOSYM, CALLSYM, CONSTSYM,
    VARSYM, PROCSYM
} SYMBOL;

// 添加 extern 声明
extern char* SNAME[SYMBOLNUM];
extern SYMBOL sym;
extern char token[MAXIDLEN + 1];
extern int num;
extern SYMBOL WSYM[WORDLEN];


int Reserve(void);
int Getsym(void);
void MyError(void);