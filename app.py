import plotly.express as px
import pandas as pd
import plotly.graph_objects as go

données = pd.read_csv('https://docs.google.com/spreadsheets/d/e/2PACX-1vSC4KusfFzvOsr8WJRgozzsCxrELW4G4PopUkiDbvrrV2lg0S19-zeryp02MC9WYSVBuzGCUtn8ucZW/pub?output=csv')

figure = px.pie(données, values='qte', names='region', title='quantité vendue par région')
figure2 = px.pie(données, values='qte', names='produit', title='Ventes par produit')


quantité_produit = données.groupby('produit')['qte'].sum().array

print(quantité_produit)
prix_produit_A = données[données['produit'] == 'Produit A']['prix'][0]
prix_produit_B = données[données['produit'] == 'Produit B']['prix'][1]
prix_produit_C = données[données['produit'] == 'Produit C']['prix'][3]

chiffre_affaire_produit_A = prix_produit_A*quantité_produit[0]
print(chiffre_affaire_produit_A)

chiffre_affaire_produit_B = prix_produit_B*quantité_produit[1]
print(chiffre_affaire_produit_B)

chiffre_affaire_produit_C = prix_produit_C*quantité_produit[2]
print(chiffre_affaire_produit_C)

chiffre_affaire_produits = [chiffre_affaire_produit_A, chiffre_affaire_produit_B, chiffre_affaire_produit_C]
labels=['Produit A', 'Produit B', 'Produit C']

figure3 = go.Figure(data=[go.Pie(labels=labels, values=chiffre_affaire_produits, title='Ventes par produit')])

figure.write_html('ventes-par-region.html')
figure2.write_html('ventes-par-region.html')
figure3.write_html('ventes-par-region.html')

print('ventes-par-région.html généré avec succès !')
print('Ventes-par-produit.html généré avec succès !')
print('Chiffre-affaire-par-produit.html généré avec succès !')
