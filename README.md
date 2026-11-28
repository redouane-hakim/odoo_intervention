# odoo_intervention

## Contexte et objectifs

Edrive, une entreprise, qui accompagne des entreprises dans la gestion de leur flotte automobile. Elle souhaite un module Odoo qui réponds au ces besoins :  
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
request_test_example.sh
```

## Prérequis 


- **Odoo 19.0**
- Modules Odoo : `base`, `stock`  

## Installation

Il existe deux méthode selon votre choix :   

### 1- Utiliser Docker 

- Lancer docker  
- Vérifier qu'il est démarré   
- Démarrer Odoo et PostgreSQL avec le compose.yml dans le projet (adapter le selon votre besoin)   
```bash  
docker compose up -d  
```
- Ouvrir un autre terminal et exécuter la commande ci-dessous pour voir les logs 
```bash
docker compose logs -f web
```
- Allez vers `http://localhost:8069`  ou votre url si ne pas lancer en local    
- Créer la database  ou importer le dump/db.zip   
En cas d'une nouvelle db :   
       1. Faite dans votre instance Odoo  : Apps → Mettre à jour la liste des applications    
       2. Rechercher  `eDrive Flotte`. 
       3. Cliquer sur `Installer`.    

**NB**

- En cas de redémarrage utiliser   
```bash 
docker compose restart web  
```
- Après que vous avez terminés, lancer la commande ci-dessous pour supprimer les container        
(ajouter *-v* pour supprimer les volumes)   
```bash 
docker compose down
```


### 2- Utiliser une instance local 


- Copier le dossier `edrive_flotte` dans le répertoire `addons` de votre instance Odoo.    
- Faite dans votre instance Odoo  : Apps → Mettre à jour la liste des applications         
**!! fait attention , ce module change le comportement du `stock_lot` !!**      
- Rechercher  `eDrive Flotte`.     
- Cliquer sur `Installer`.     

## Configuration & Utilisation   


### Méthode manuelle 

- Aller vers paramètre -> inventaire et activer `Track by Lots or Serial Numbers` pour les produits   
- Dans paramètre, activer `Customers can generate API Keys`  
- Créer un produit du nom `Vehicule` dans l'inventaire et activer le `tracking by lot`
- Donner au group `portal` le droit de créé leurs `API KEY` 
- Créer un group `portal_stock` qui hérite les droits du `portal` et en ajoute à lui la permission de lecture de stock_lot 
- Créer trois utilisateurs : portal avec group `portal_stock`, user avec : group `Agent intervention` et `inventory : user` et un autre user avec group `Administrateur intervention` et  `inventory : user`
- Créér un API KEY du portal (durée 1 jour)  
- Exécuter le fichier `request_test_example.sh` en remplaçant 'API KEY' avec l'un du portal (simuler system externe)  

### Méthode importation  

- Accéder  le url `http://localhost:8069/web/database/manager` si Odoo est lancé en local  
- Importer le dump/db.zip dans Odoo  
- Les utilisateurs existants (rôle , login/password) :   
        -  Superuser , admin/admin    
        -  portal , extern1@gmail.com/123456    
        -  user(agent) ,  intervention_agent1@gmail.com/123456    
        -  user(administrateur) , intervention_admin1@gmail.com/123456    

- Créer API KEY pour portal (durée 1 jour)    
- Exécuter le fichier `request_test_example.sh` en remplaçant 'API KEY' avec l'un du portal (simuler system externe)  

## Architecture et choix techniques


### Diagramme de modèles   
<img width="11374" height="3968" alt="image" src="https://github.com/user-attachments/assets/50c787a6-9e27-476a-b295-eb3ee2ae8a34" />

Comme on peut le voir dans le schéma, nous avons choisi de créer un nouveau modèle `edrive_flotte_intervention`, puisque aucun modèle existant ne permet de représenter correctement la relation entre les opérations d'entretien et de réparation des véhicules. En revanche, les véhicules peuvent être considérés comme des produits, vu que le système a principalement pour objectif de gérer leurs mouvements d'entrée et de sortie. Cette approche présente une certaine similarité avec le fonctionnement de stock.lot, que nous avons retenu comme solution. Ainsi que l'entreprise a principalement besoin d'assurer le suivi de ces mouvements. Il n'est donc pas nécessaire de mettre en place une gestion de stock complexe pour chaque véhicule. Un suivi basé sur stock.lot reste suffisant pour répondre à ce besoin.

### Gestion des droits
<img width="500" height="500" alt="Hiérarchie des droits d’intervention" src="https://github.com/user-attachments/assets/ad191fe6-789e-48fc-8333-a8c8dbbeba9a" />

Le choix d'hériter de base.group_user au lieu d'utiliser directement le Superuser est lié à la gestion des permissions dans une entreprise. En effet, tous les employés n'ont pas forcément besoin d'accéder aux interventions. Par exemple, un employé du service des ressources humaines n'a pas nécessairement besoin de consulter ou de gérer les interventions. Il est donc préférable de partir d'un groupe de base et de définir les droits selon le rôle de chaque utilisateur. De même, donner les droits du Superuser à un administrateur des interventions serait trop risqué. Cet administrateur doit pouvoir gérer les interventions, mais il ne doit pas avoir accès à toutes les fonctionnalités du système, comme la gestion des utilisateurs ou des salaires. C'est pour cette raison que nous avons adopté la hiérarchie présentée dans l'image, afin de séparer les responsabilités et de limiter les accès selon les besoins de chaque utilisateur.



### Communication avec un système externe

<img width="7428" height="3104" alt="image" src="https://github.com/user-attachments/assets/30e0b627-c7ec-4748-83a6-b51b2542a2f7" />

Pour la communication externe, comme il s'agit d'un échange entre deux systèmes, il est mieux de choisir la JSON-RPC au lieu de passer par une communication HTTP classique. Pour l'authentification, nous avons opté pour `bearer auth` (API Key) afin d'éviter l'utilisation directe d'un login et d'un mot de passe, qui peuvent présenter un risque s'ils sont interceptés ou volés. En plus, la clé API peut être renouvelée régulièrement (durée 1 jour) pour renforcer la sécurité des échanges et limiter les risques d'utilisation non autorisée. Enfin, le système externe utilise un utilisateur de type `Portal` pour effectuer les opérations nécessaires, qui permet d'éviter de consommer une licence utilisateur interne, tout en gardant un compte dédié à la communication entre les deux systèmes.

## Capture d'écrant du simulation de système externe

1. Prendre le `API KEY`  

<img width="662" height="228" alt="Screenshot 2026-11-28 174645" src="https://github.com/user-attachments/assets/0ed78c83-b2a1-4be9-83c0-cbb61d735a62" />


2. Lancement du Requéte en Bash  

<img width="727" height="153" alt="Screenshot 2026-11-28 174622" src="https://github.com/user-attachments/assets/963286f6-9123-48f6-9902-8105d317a8c4" />











*Module distribué sous licence LGPL-3.*
