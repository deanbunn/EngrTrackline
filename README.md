## EngrTrackline

A project aimed at chronicling my journey of learning and advancement in electronics, mathematics, and robotics.


### Development Environment Commands

Install pip and venv
```bash
sudo apt install python3-pip python3-venv
```
Create Python Virtual Environment
```bash
python3 -m venv DarkVenv
```
Start Virtual Python Environment
```bash
source ./DarkVenv/bin/activate
```
Install Django 
```bash
pip3 install django
```
Update Django
```bash
pip3 install --upgrade django
```
Stop Virtual Python Environment
```bash
deactivate
```

### Django Project Commands

Create Django Project Folder
```bash
mkdir EngrTrackline
cd EngrTrackline
django-admin startproject engrtrackline .
```
Initialize SQLite Database
```bash
python manage.py migrate
```
Run Local Server
```bash
python manage.py runserver
```
Create App Inside Project Folder
```bash
python manage.py startapp tracklineapp
```
Open Django Shell Session
```bash
python manage.py shell
```
Make App Migrations
```bash
python manage.py makemigrations tracklineapp
```
Create Database Super User
```bash
python manage.py createsuperuser
```
