@echo off
python donnees.py
python src\train.py 100 4
python src\train.py 200 8
python src\train.py 300 12
python src\train.py 500 16
python src\train.py 600 24
echo TP1 termine - consultez http://127.0.0.1:5000
