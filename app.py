import plotly.express as px
import pandas as pd



données = pd.read_csv('https://docs.google.com/spreadsheets/d/e/2PACX-1vSC4KusfFzvOsr8WJRgozzsCxrELW4G4PopUkiDbvrrV2lg0S19-zeryp02MC9WYSVBuzGCUtn8ucZW/pub?output=csv')

figure = px.pie(données, values='qte', names='region', title='quantité vendue par région')
figure2 = px.pie(données, values='qte', names='produit', title='Ventes par produit')
figure3 = px.pie(données, values='qte', names='produit', title='Chiffre d\'affaire par produit')


# print(données.count) 
quantité_produit = données.groupby('produit')['qte'].sum()

print(quantité_produit)
prix_produit_A = données[données['produit'] == 'Produit A']['prix'][0]
prix_produit_B = données[données['produit'] == 'Produit B']['prix'][1]
prix_produit_C = données[données['produit'] == 'Produit C']['prix'][3]



print(prix_produit_B)



# données['produit'] = données.qte * données.prix
# print(données['produit'])


figure.write_html('ventes-par-region.html')
figure2.write_html('ventes-par-region.html')
figure3.write_html('ventes-par-region.html')

print('ventes-par-région.html généré avec succès !')
print('Ventes-par-produit.html généré avec succès !')
print('Chiffre-affaire-par-produit.html généré avec succès !')
