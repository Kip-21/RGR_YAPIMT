# РГЗ № 4, вариант 7

## Сборка и запуск

В Visual Studio откройте `YapimtLab4.sln`, выберите `Debug | Win32`, выполните сборку сочетанием `Ctrl+Shift+B` и запустите программу сочетанием `Ctrl+F5`. В консоли введите одно число.

Для сборки из корневой папки проекта выполните:

```powershell
.\code\build.bat
.\code\run.bat
```

## Проверка

После сборки выполните:

```powershell
python .\tests\run_tests.py
```

Сценарий проверяет семь требуемых случаев. Фактический результат каждого запуска записывается в `results.csv`.

## Отчёт

График хранится в `report\graph.png`, его исходник — `report\graph.py`. Исходник отчёта — `report\report.tex`; титульный фон находится в `report\assets\cover_template.png`. Для обновления графика нужны Python, Matplotlib и NumPy. Для сборки отчёта нужны XeLaTeX и шрифты Times New Roman, Consolas и Calibri Light. Из папки `report` выполните:

```powershell
xelatex -interaction=nonstopmode -halt-on-error report.tex
xelatex -interaction=nonstopmode -halt-on-error report.tex
```
