GUÍA · First Echo

Given a list of integers, return the first value you encounter for the
second time. Return None if no value repeats.

[7, 4, 4, 7] -> 4
[5, 2, 8] -> None

Ejemplo distinto: vas marcando códigos conforme llegan a una fila.
Al llegar cada código solo importa si estaba marcado, no en qué posición.
Un set sirve para guardar esas marcas. Antes de programar, explica
por qué se comprueba la marca antes de agregar el código actual.
