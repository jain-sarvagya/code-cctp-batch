#!/bin/bash
read a
read b
if [ $a -gt $b ]
then
    echo "$a is grater then b"
else
    echo "$b is grater then a"
fi