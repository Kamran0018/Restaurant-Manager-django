import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'restaurant_management.settings')
django.setup()

from menu.models import Category, MenuItem

indian_cat, _ = Category.objects.get_or_create(name='Indian')
pasta_cat, _ = Category.objects.get_or_create(name='Pasta')

# 1. Fix Chicken Biryani -> Indian Category
biryani_items = MenuItem.objects.filter(name__icontains='biryani')
for item in biryani_items:
    item.category = indian_cat
    item.image = 'menu_items/ChickenBiryan.jpeg'
    item.save()
    print(f"Fixed Biryani -> Category: {indian_cat.name}, Image: {item.image}")

# 2. Fix Chicken Carbonara -> Pasta Category
carbonara_items = MenuItem.objects.filter(name__icontains='carbonara')
for item in carbonara_items:
    item.category = pasta_cat
    item.image = 'menu_items/ChickenCarbonar.jpeg'
    item.save()
    print(f"Fixed Carbonara -> Category: {pasta_cat.name}, Image: {item.image}")

print("Done! Database categories and images fixed.")
