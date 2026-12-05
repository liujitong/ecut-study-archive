%{
#include "Basedata.h"
#include "Symbol.h"
extern char token[];
extern int num, col, row, flag;
extern SYMBOL sym;
%}

%option noyywrap
%option never-interactive

WS          [ \t]+
NEWLINE     \n
ID          [a-zA-Z][a-zA-Z0-9_]*
NUM         [0-9]+

%%

{WS}        { col += yyleng; }
{NEWLINE}   { row++; col = 1; }

{ID}        {
    strcpy(token, yytext);
    int k = Reserve();
    sym = (k != -1) ? WSYM[k] : IDENT;
    col += yyleng;
    return 1;
}

{NUM}       {
    strcpy(token, yytext);
    num = atoi(yytext);
    sym = NUMBER;
    col += yyleng;
    return 1;
}

"+"         { sym = PLUS; return 1; }
"-"         { sym = MINUS; return 1; }
"*"         { sym = TIMES; return 1; }
"/"         { sym = SLASH; return 1; }
"("         { sym = LPAREN; return 1; }
")"         { sym = RPAREN; return 1; }
"="         { sym = EQL; return 1; }
"#"         { sym = NEQ; return 1; }
","         { sym = COMMA; return 1; }
"."         { sym = PERIOD; return 1; }
";"         { sym = SEMICOLON; return 1; }
">="        { sym = GEQ; return 1; }
">"         { sym = GTR; return 1; }
"<="        { sym = LEQ; return 1; }
"<"         { sym = LSS; return 1; }
":="        { sym = BECOMES; return 1; }

"<<EOF>>"   { 
    flag = ENDFILE; 
    return flag; 
}

.           { 
    strcpy(token, yytext); 
    return 0; 
}

%%
