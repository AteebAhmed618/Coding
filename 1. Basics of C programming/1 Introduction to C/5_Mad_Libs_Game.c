#include <stdio.h>
#include <string.h>

int main() {
    
    // MAD LIBS GAME

    char noun[50] = "";
    char verb[50] = "";
    char adjevtive1[50] = "";
    char adjevtive2[50] = "";
    char adjevtive3[50] = "";

    printf("Enter an adjective(description): ");
    fgets(adjevtive1, sizeof(adjevtive1), stdin);
    adjevtive1[strlen(adjevtive1) - 1] = '\0';

    printf("Enter a noun (animal or person): ");
    fgets(noun, sizeof(noun), stdin);
    noun[strlen(noun) - 1] = '\0';

    printf("Enter an adjective (description): ");
    fgets(adjevtive2, sizeof(adjevtive2), stdin);
    adjevtive2[strlen(adjevtive2) - 1] = '\0';
    
    printf("Enter a verb (ending /w -ing): ");
    fgets(verb, sizeof(verb), stdin);
    verb[strlen(verb) - 1] = '\0';

    printf("Enter an adjective(description): ");
    fgets(adjevtive3, sizeof(adjevtive3), stdin);
    adjevtive3[strlen(adjevtive3) - 1] = '\0';

    printf("%s is %s and %s and %s while %s too", noun, adjevtive1, adjevtive2, adjevtive3, verb);

    return 0;
}
