

pip install django
pip show django
pip install Pillow
pip install djangorestframework
django-admin startproject marketmap .

pip install django-filter


## Endi app lar ni yaratib olamiz
python manage.py startapp products
python manage.py startapp shops
python manage.py startapp orders
python manage.py startapp delivery
python manage.py startapp accounts
python manage.py startapp reviews     -->  Sharhlar va Reytinglar
python manage.py startapp core
python manage.py startapp markets
python manage.py startapp customers
python manage.py startapp payments


## Endi app larni makemigrations va migrate qilamiz  runserver
python manage.py makemigrations
python manage.py migrate
python manage.py runserver


##  Endi API lar yozamiz barcha app lar uchun
##  # shops/serializers.py,     # shops/views.py,     # shops/urls.py, 
##  # products/serializers.py,  # products/views.py,  # products/urls.py,
##  # delivery/serializers.py,  # delivery/views.py,  # delivery/urls.py,


##  Endi admin site ni faqat bir marta ruyhatdan o'tqazamiz
## # core/admin.py,  shops/admin.py,  products/admin.py,  orders/admin.py,  
## # delivery/admin.py


## admen panel yaratish 
python manage.py createsuperuser




## token olish cmd ga yuboriladi runserver qilib 
curl -X POST http://127.0.0.1:8000/api/login/ -H "Content-Type: application/json" -d "{\"username\":\"jahongir\", \"password\":\"root\"}"

## mana token 
eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoiYWNjZXNzIiwiZXhwIjoxNzU1Nzc0MjgzLCJpYXQiOjE3NTU3NzM5ODMsImp0aSI6ImJjMWE0MWIwZTI3MDRjZWNiMWY3YTI0YmRjOWFkNjZmIiwidXNlcl9pZCI6IjMifQ.P6xNeHYPUVYQF83-vY3XJA35777Ryl416xa0H-SebyQ
## Endi /api/deliveries/ endpointga token bilan murojaat qilamiz:
curl -H "Authorization: Bearer <access_token>" http://127.0.0.1:8000/api/deliveries/
curl -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoiYWNjZXNzIiwiZXhwIjoxNzU1Nzc0MjgzLCJpYXQiOjE3NTU3NzM5ODMsImp0aSI6ImJjMWE0MWIwZTI3MDRjZWNiMWY3YTI0YmRjOWFkNjZmIiwidXNlcl9pZCI6IjMifQ.P6xNeHYPUVYQF83-vY3XJA35777Ryl416xa0H-SebyQ" http://127.0.0.1:8000/api/deliveries/

curl -H "Authorization: Bearer <access_token>" http://127.0.0.1:8000/api/deliveries/










