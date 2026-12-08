import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'personalchef.settings')
django.setup()

from accounts.models import User, ChefProfile, CustomerProfile
from chefs.models import Cuisine, Dish, Availability
from reviews.models import Review
from datetime import date, timedelta

if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@personalchef.com', 'admin12345')

cuisine_names = ['Italian', 'Mexican', 'Japanese', 'Indian', 'French', 'Mediterranean', 'Thai', 'American', 'Chinese']
cuisines = {}
for name in cuisine_names:
    c, _ = Cuisine.objects.get_or_create(name=name)
    cuisines[name] = c

if not User.objects.filter(username='chef_maria').exists():
    chef1 = User.objects.create_user('chef_maria', 'maria@personalchef.com', 'chefpass123',
                                      first_name='Maria', last_name='Rossi', user_type='chef')
    ChefProfile.objects.create(user=chef1, bio='Italian cuisine specialist with 12 years of fine dining experience.',
                                years_of_experience=12, location='Skopje, MK', hourly_rate=45)
    Dish.objects.create(chef=chef1, name='Handmade Tagliatelle al Ragu', description='Slow-cooked beef ragu with fresh egg pasta.', price=22)
    Dish.objects.create(chef=chef1, name='Margherita Pizza', description='Classic wood-fired pizza with san marzano tomatoes '
                                                                         'and buffalo mozzarella.', price=16, is_vegetarian=True)
    for dish in Dish.objects.filter(chef=chef1):
        dish.cuisines.add(cuisines['Italian'])
    for i in range(1, 15):
        Availability.objects.get_or_create(chef=chef1, date=date.today() + timedelta(days=i), defaults={'is_available': i % 3 != 0})

if not User.objects.filter(username='chef_kenji').exists():
    chef2 = User.objects.create_user('chef_kenji', 'kenji@personalchef.com', 'chefpass123',
                                      first_name='Kenji', last_name='Sato', user_type='chef')
    ChefProfile.objects.create(user=chef2, bio='Sushi master trained in Tokyo, specializing in omakase experiences.',
                                years_of_experience=9, location='Skopje, MK', hourly_rate=60)
    Dish.objects.create(chef=chef2, name='Omakase Sushi Set', description='Chef-selected nigiri and sashimi, 12 pieces.', price=55)
    Dish.objects.create(chef=chef2, name='Miso Ramen', description='Rich miso broth with chashu pork and soft egg.', price=18)
    for dish in Dish.objects.filter(chef=chef2):
        dish.cuisines.add(cuisines['Japanese'])
    for i in range(2, 20, 2):
        Availability.objects.get_or_create(chef=chef2, date=date.today() + timedelta(days=i), defaults={'is_available': True})

if not User.objects.filter(username='customer_ana').exists():
    cust1 = User.objects.create_user('customer_ana', 'ana@example.com', 'customerpass123',
                                      first_name='Ana', last_name='Petrova', user_type='customer')
    CustomerProfile.objects.create(user=cust1, location='Skopje, MK')
    chef1 = User.objects.get(username='chef_maria')
    chef2 = User.objects.get(username='chef_kenji')
    Review.objects.get_or_create(chef=chef1, customer=cust1, rating=5, comment='Absolutely incredible pasta, Maria is a true artist!')
    Review.objects.get_or_create(chef=chef2, customer=cust1, rating=4, comment='Great sushi experience, will book again.')

if not User.objects.filter(username='chef_bobo').exists():
    chef3 = User.objects.create_user('chef_bobo', 'bobo@personalchef.com', 'chefpass1234',
                                      first_name='Bobo', last_name='Manevski', user_type='chef')
    ChefProfile.objects.create(user=chef3, bio='Experienced chef in Mexican cuisine with 15 years of experience.',
                                years_of_experience=15, location='Skopje, MK', hourly_rate=50)
    Dish.objects.create(chef=chef3, name='Pozole', description='Soup or stew made with hominy', price=50)
    Dish.objects.create(chef=chef3, name='Tamales', description='Traditional Mesoamerican dish made from corn dough called masa, filled '
                                                                'with meats, cheeses, or sweet ingredients, wrapped in a corn husk or banana leaf, and steamed', price=22)
    for dish in Dish.objects.filter(chef=chef3):
        dish.cuisines.add(cuisines['Mexican'])
    for i in range(2, 20, 2):
        Availability.objects.get_or_create(chef=chef3, date=date.today() + timedelta(days=i), defaults={'is_available': True})


print("Seed data created.")
