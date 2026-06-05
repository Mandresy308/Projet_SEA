#include <iostream>
#include <cstdlib>
#include <sys/wait.h>

using namespace std;
int main() {
    string action, teacher, prefix;
    string cmd; 
    int nb;
    pid_t pid ;
    pid= fork();
    

    if (pid == 0) 
    { 
        cout << "Veuillez saisir les paramètres de votre création d'utilisateur : " << endl;
        cout << "Action (add/del) : ";
        cin >> action;
        cout << "Nom teacher : ";
        cin >> teacher;
        cout << "Prefix etudiants : ";
        cin >> prefix;
        cout << "Nombre etudiants : ";
        cin >> nb;
        
        //execution du script bash
        cmd = "sudo bash userctr.sh " + action + " " + teacher + " " + prefix + " " + to_string(nb);
        system(cmd.c_str());
    } 
    else 
    {
        wait(NULL);
        std::cout << "Commande terminée" << std::endl;
    }
   

    return 0;
}