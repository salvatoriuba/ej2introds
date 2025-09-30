#!/bin/bash

PROYECTO ="mi_proyecto"

mkdir -p $PROYECTO
cd $PROYECTO || exit

pipenv --python 3

pipenv install flask

mkdir -p static/css
mkdir -p static/images
mkdir -p templates

touch app.py

echo "Activa el entorno con: pipenv shell"
