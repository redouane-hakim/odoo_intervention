# odoo_intervention

## Contexte et objectifs

Edrive , une entreprise , qui accompagne des entreprises dans la gestion de leur flotte automobile. Elle souhaite un module Odoo qui réponds au ces besoins :  
- Lorsqu’un véhicule nécessite un entretien ou une réparation, une intervention est enregistrée afin de suivre les travaux.   
- Les utilisateurs doivent pouvoir consulter la liste des interventions, accéder à leur détail et les rechercher  
- Deux profils utilisateurs (administrateur et agent) doivent être disponibles.  
- Un système externe de suivi de flotte doit pouvoir récupérer la liste des interventions et leurs informations au chaud  ainsi que l’accès doit être authentifié et limité à la consultation.  

*odoo_intervention* répond à ces problèmes en s'appuyant sur un module personnalisé Odoo : `eDrive Flotte`  qui inclut un nouveau modèle **edrive_flotte_intervention** et **stock_lot** qui existe déjà dans Odoo, des views dédier, des profils de sécurités et un `Controller` pour les systèmes externes baser sur `bearer auth`.    
 


## Structure du Réalisation 

```
costum_addons/
├── models/      
├── views/        
├── security/    
dump/
├── db.zip
compose.yml
request_test_exemple.sh
```

## Prérequis 


- **Odoo 19.0**
- Modules Odoo : `base`, `stock`  

## Installation

Il existe deux méthode selon votre choix :   

### 1- Utiliser Docker 

- Lancer docker  
- Vérifier qu'il est démarré   
- Démarrer Odoo et PostgreSQL avec le compose.yml dans le projet, adapter le selon votre besoin   
```bash  
docker compose up -d  
```
- Ouvrir un autre terminal est exécuter la commande au dessous pour voir les logs 
```bash
docker compose logs -f web
```
- Allez vers `http://localhost:8069`  ou votre url si ne pas lancer en local  
- Créer la database  ou importer le dump/db.zip
En cas d'une nouvelle db : 
       1. Faite dans votre instance Odoo  : Apps → Mettre à jour la liste des applications ,   
       2. Rechercher  `eDrive Flotte`. 
       3. Cliquer sur `Installer`.    

**NB**

- En cas de redémarrage utiliser   
```bash 
docker compose restart web
```
- Après que vous avez terminés lancer la commande au dessous pour supprimer les container      
(ajouter *-v* pour supprimer les volumes aussi)

```bash 
docker compose down
```


### 2- Utiliser une instance local 


- Copier le dossier `edrive_flotte` dans le répertoire `addons` de votre instance Odoo.   
- Faite dans votre instance Odoo  : Apps → Mettre à jour la liste des applications ,       
**!! faire attention cette module change le comportement du `stock_lot` !!**     
- Rechercher  `eDrive Flotte`.     
- Cliquer sur `Installer`.     

## Configuration & Utilisation   


### Méthode manuelle 

- Aller vers paramètre -> inventaire et activer `Track by Lots or Serial Numbers` pour les produits   
- Dans paramètre activer `Customers can generate API Keys`  
- Créer un produit du nom `Vehicule` dans l'inventaire et activer le `tracking by lot`
- donner au group `portal` le droit de créé leurs `API KEY` 
- Créer un group `portal_stock` qui hérite les droits du `portal` et en ajoute a lui la permission de lecture de stock_lot 
- Crée trois utilisateurs : portal avec group `portal_stock` , user avec : group `Agent intervention` et `inventory : user`   et un autre user avec group `Administrateur intervention` et  `inventory : user`
- Créé un API KEY du portal (durée 1 jour)  
- Exécuter le fichier `request_test_example.sh` en remplaçant 'API KEY' avec l'un du portal (simuler system externe)  

### Methode importation

- Accéder  le url `http://localhost:8069/web/database/manager` si en local autre remplacer le localhost avec le votre   
- Importer le dump/db.zip dans Odoo  
- Les utilisateurs existants (rôle , login/password) :   
        -  Superuser , admin/admin    
        -  portal , extern1@gmail.com/123456    
        -  user(agent) ,  intervention_agent1@gmail.com/123456    
        -  user(administrateur) , intervention_admin1@gmail.com/123456    

- Crée API KEY pour portal (durée 1 jour)    
- Exécuter le fichier `request_test_example.sh` en remplaçant 'API KEY' avec l'un du portal (simuler system externe)  

## Architecture et choix techniques


### digramme de model 
<img width="11374" height="3968" alt="image" src="https://github.com/user-attachments/assets/50c787a6-9e27-476a-b295-eb3ee2ae8a34" />



### gestion des droits
<img width="500" height="500" alt="Hiérarchie des droits d’intervention" src="https://github.com/user-attachments/assets/ad191fe6-789e-48fc-8333-a8c8dbbeba9a" />




### Communication avec un système externe

<img width="7428" height="3104" alt="image" src="https://github.com/user-attachments/assets/30e0b627-c7ec-4748-83a6-b51b2542a2f7" />


## Capture d'écrant du simulation de système externe

1. Prendre le `API KEY`  

<img width="662" height="228" alt="Screenshot 2026-11-28 174645" src="https://github.com/user-attachments/assets/0ed78c83-b2a1-4be9-83c0-cbb61d735a62" />


2. Lancement du Requéte en Bash  

<img width="727" height="153" alt="Screenshot 2026-11-28 174622" src="https://github.com/user-attachments/assets/963286f6-9123-48f6-9902-8105d317a8c4" />











*Module distribué sous licence LGPL-3.*
