#!/bin/bash

if [ -z "$1" ] || [ -z "$2" ]; then
    echo "Erreur : usage = add|del teacher prefix nombre"
    exit 1
fi

if [ "$1" = "add" ]
then
    	
	useradd -m "$2"
	pass=$((10000000 + RANDOM % 90000000))
	echo "$2:mdp$pass" | chpasswd
        echo "$2:$pass"

	if [ -z "$3" ];then
                echo "Erreur : prefix d'étudiants invalide"
                exit 1
        fi

        if [ -z "$4" ] || [ "$4" -le 0 ]; then
        	echo "Erreur : nombre d'étudiants invalide"
                exit 1
        fi
    
	for ((i=1; i<=$4; i++))
	do

    		nom="${3}${i}"

   	 	useradd -m "$nom"

   		pass=$((10000000 + RANDOM % 90000000))

    		echo "$nom:mdp$pass" | chpasswd

   		 echo "$nom:$pass"
	done	

elif [ "$1" = "del" ]
then
    
	deluser --remove-home "$2"

	 if [ -z "$3" ];then
                echo "Erreur : prefix d'étudiants invalide"
                exit 1
         fi
    	
	 if [ -z "$4" ] || [ "$4" -le 0 ]; then
                echo "Erreur : nombre d'étudiants invalide"
         	exit 1
         fi
	
	for ((i=1; i<=$4; i++))
	do
                nom="${3}${i}"
                deluser --remove-home "$nom"

        done    
else
    echo "Usage : sh userctr.sh add|del teacher stu nombre"
fi
