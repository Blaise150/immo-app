import os
import sys
import django

# Setup Django
sys.path.append(os.path.join(os.path.dirname(__file__), '../backend'))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'immo_api.settings')
django.setup()

from django.contrib.auth import get_user_model
from properties.models import Property
import random

User = get_user_model()

print("🚀 Génération des données...")
print("=" * 60)

# Créer utilisateur de test
if not User.objects.filter(email='john@test.fr').exists():
    User.objects.create_user(
        username='john',
        email='john@test.fr',
        password='test123',
        first_name='John',
        last_name='Doe'
    )
    print("✓ User créé: john@test.fr / test123")

# Données villes
CITIES_DATA = {
    'Paris': {'zip_codes': ['75001', '75002', '75003', '75004', '75005'], 'count': 30},
    'Monaco': {'zip_codes': ['98000'], 'count': 15},
    'Nice': {'zip_codes': ['06000', '06100', '06200'], 'count': 25},
    'Lyon': {'zip_codes': ['69001', '69002', '69003'], 'count': 15},
    'Marseille': {'zip_codes': ['13001', '13002', '13003'], 'count': 15},
}

PROPERTY_TYPES = ['appartement', 'maison', 'studio', 'villa']
TRANSACTION_TYPES = ['vente', 'location']

count = 0

for city, data in CITIES_DATA.items():
    print(f"\n📍 Création de {data['count']} biens à {city}...")
    
    for i in range(data['count']):
        property_type = random.choice(PROPERTY_TYPES)
        transaction_type = random.choice(TRANSACTION_TYPES)
        surface = random.randint(30, 200)
        rooms = random.randint(1, 5)
        bedrooms = max(1, rooms - 1)
        
        # Prix selon ville
        base_prices = {
            'Paris': 10000 if transaction_type == 'vente' else 30,
            'Monaco': 20000 if transaction_type == 'vente' else 60,
            'Nice': 5000 if transaction_type == 'vente' else 20,
            'Lyon': 4000 if transaction_type == 'vente' else 15,
            'Marseille': 3500 if transaction_type == 'vente' else 14,
        }
        price = base_prices[city] * surface * random.uniform(0.8, 1.2)
        
        Property.objects.create(
            title=f"{property_type.capitalize()} {rooms}P - {city}",
            description=f"Magnifique {property_type} de {rooms} pièces situé à {city}. Surface de {surface}m².",
            reference=f"{city[:3].upper()}{str(count+1).zfill(4)}",
            transaction_type=transaction_type,
            property_type=property_type,
            price=round(price, 2),
            surface=surface,
            rooms=rooms,
            bedrooms=bedrooms,
            bathrooms=random.randint(1, 2),
            address=f"{random.randint(1, 200)} Rue Example",
            city=city,
            zip_code=random.choice(data['zip_codes']),
            status='disponible',
            featured=(count % 10 == 0)
        )
        count += 1

print(f"\n✅ {count} biens créés avec succès !")
print(f"📊 Total biens: {Property.objects.count()}")
print(f"📊 Total users: {User.objects.count()}")
print("=" * 60)