#include "Basedata.h"
#include "Symbol.h"
#include <conio.h>
#include <string.h> // 添加 string.h

extern FILE* yyin, * yyout;

void Init(void);
void Quit(void);

int main() {
    Init();
    if (!yyin) return 1;

    fprintf(yyout, "\n     TOKEN       SYM         NUM");
    do {
        int flag = Getsym();
        if (flag == ENDFILE) break;
        if (flag) {
            fprintf(yyout, "\n%10s %10s      %d", token, SNAME[sym], num);
        }
        else {
            fprintf(yyout, "\n%10s", token);
            MyError();
        }
    } while (1);

    Quit();
    return 0;
}

void Init(void) {
    char temp[256];
    printf("\nPlease input your file name:");
    fgets(temp, sizeof(temp), stdin);
    temp[strcspn(temp, "\n")] = '\0'; // 处理换行符

    if ((yyin = fopen(temp, "rt")) == NULL) {
        fprintf(stderr, "Cannot open input file %s.\n", temp);
        exit(1);
    }

    if ((yyout = fopen("mydata.dat", "wt")) == NULL) {
        fprintf(stderr, "Cannot create output file.\n");
        exit(1);
    }
}

void Quit(void) {
    fclose(yyin);
    fclose(yyout);
}