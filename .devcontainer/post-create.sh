#!/usr/bin/env bash
set -e
pip install --upgrade pip
pip install -r requirements.txt
[ -f .env ] || cp .env.example .env
python -c "from agencia.herramientas import preparar_bd; preparar_bd(); print('Base de datos del inventario lista')"
