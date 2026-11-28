# odoo_intervention

## Contexte et objectifs

Edrive Une entreprise qui accompagne des entreprises dans la gestion de leur flotte automobile. il souhaite un module odoo qui reponds au ces besoins :
- Lorsqu’un véhicule nécessite un entretien ou une réparation, une intervention est enregistrée afin de suivre les travaux. 
- Les utilisateurs doivent pouvoir consulter la liste des interventions, accéder à leur détail et les rechercher
- Deux profils utilisateurs(administrateur et agent) doivent être disponibles.
- Un système externe de suivi de flotte doit pouvoir récupérer la liste des interventions et leurs informations au chaud et  L’accès doit être authentifié et limité à la consultation.

*odoo_intervention* répond à ces problèmes en s'appuyant sur un module personalisé odoo : `eDrive Flotte`  qui inclut un nouveau modéle **edrive_flotte_intervention** et **stock_lot** qui existe déjà dans odoo , des views dédier , des profils de sécurités et un controller pour les systémes externes baser sur bearer auth .


## Prérequis 


- **Odoo 19.0**
- Modules Odoo : `base`, `stock`

## Installation

il existe deux methode selon votre choix :

### 1-Utiliser Docker 

- lancer docker
- verifier qu'il est demaré  
- Démarrer Odoo et PostgreSQL avec le compose.yml dans le projet adapter le selon votre besoin
```bash
docker compose up -d
```
- ouvrir une autre terminal est executer la commande au dessous pour voir les logs
```bash
docker compose logs -f web
```
- allez vers `http://localhost:8069`  ou votre url si pas lancer en local
- créer la database avec votre donner ou importer le dump/db.zip
en cas d'une nouvelle db :
- faite dans votre instance odoo  : Apps → Mettre à jour la liste des applications ,
- Rechercher  `eDrive Flotte`.
- Cliquer sur `Installer`.

**NB**

- en cas de redémarage utiliser
```bash 
docker compose restart web
```
- aprés que vous êtes terminés lancer pour supprimer les container 
(ajouter *-v* pour supprimer les volumes aussi)

```bash 
docker compose down
```


### 2- utiliser une instance local 


- Copier le dossier `edrive_flotte` dans le répertoire `addons` de votre instance Odoo.
- faite dans votre instance odoo  : Apps → Mettre à jour la liste des applications ,  
**!! faire attention cette module change le comportement du `stock_lot` !!**
- Rechercher  `eDrive Flotte`.
- Cliquer sur `Installer`.

## Configuration & Utilisation 


### methode manuelle

- aller vers paramétre -> inventaire et activer `Track by Lots or Serial Numbers` pour les produits
- dans paramétre activer `Customers can generate API Keys`
- crée un produit du nom `Vehicule` dans l'inventaire et activer le tracking by lot
- crée trois utilisateurs : portal , user avec group `Agent intervention`  et user avec group `Administrateur intervention`
- créé un API KEY du portal (durée 1 jour)
- executer le fichier `request_test_exemple.sh` en remplaçant 'API KEY' avec l'un du portal (simuler system externe)

### methode importation

- accéder  le url `http://localhost:8069/web/database/manager` si en local autre remplacer le localhost avec le votre
- importer le dump/db.zip dans odoo
- les utilsateurs existants(role , login/password) :  
        -  superuser , admin/admin  
        -  portal , extern1@gmail.com/123456  
        -  user(agent) ,  intervention_agent1@gmail.com/123456  
        -  user(administrateur) , intervention_admin1@gmail.com/123456  

- crée API KEY pour portal (durée 1 jour) 
- executer le fichier `request_test_exemple.sh` en remplaçant 'API KEY' avec l'un du portal (simuler system externe)

## Architecture et choix techniques


### digramme de model 
<img width="11374" height="3968" alt="image" src="https://github.com/user-attachments/assets/50c787a6-9e27-476a-b295-eb3ee2ae8a34" />



### gestion des droits
<img width="500" height="500" alt="Hiérarchie des droits d’intervention" src="https://github.com/user-attachments/assets/ad191fe6-789e-48fc-8333-a8c8dbbeba9a" />




### Communication avec un système externe

<img width="7428" height="3104" alt="image" src="https://github.com/user-attachments/assets/30e0b627-c7ec-4748-83a6-b51b2542a2f7" />


## Screenshots du simulation de système externe

1. Prendre le `API KEY`  

<img width="662" height="228" alt="Screenshot 2026-11-28 174645" src="https://github.com/user-attachments/assets/0ed78c83-b2a1-4be9-83c0-cbb61d735a62" />


2. Lancement du Requéte en Bash  

<img width="727" height="153" alt="Screenshot 2026-11-28 174622" src="https://github.com/user-attachments/assets/963286f6-9123-48f6-9902-8105d317a8c4" />











*Module distribué sous licence LGPL-3.*
