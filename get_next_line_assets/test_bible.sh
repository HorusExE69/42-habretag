#!/bin/sh
# Teste get_next_line sur un gros fichier (bible.txt d'ici, sinon
# ../get_next_line/bible.txt) sans toucher
# au code : relit tout le fichier avec gnl, compare la sortie à l'original
# (cmp), compte les lignes et chronomètre, pour plusieurs BUFFER_SIZE.
#
#   sh test_bible.sh                    BUFFER_SIZE 1 42 1000 100000
#   sh test_bible.sh 1 42               seulement ceux-là
#   sh test_bible.sh -b                 version bonus
#   sh test_bible.sh -m 42              + vérif mémoire (valgrind/asan, lent)
#   sh test_bible.sh -f autre.txt 42    un autre fichier
#
# À lancer depuis n'importe où : les chemins sont relatifs au script.

cd "$(dirname "$0")" || exit 1
GNL=../get_next_line
if [ -f bible.txt ]; then FILE=bible.txt; else FILE=$GNL/bible.txt; fi
BONUS=0
MEM=0

while [ $# -gt 0 ]; do
	case $1 in
		-b) BONUS=1; shift ;;
		-m) MEM=1; shift ;;
		-f) FILE=$2; shift 2 ;;
		-h) sed -n '2,13p' "$0"; exit 0 ;;
		*) break ;;
	esac
done
SIZES="${*:-1 42 1000 100000}"

if [ ! -f "$FILE" ]; then
	echo "fichier introuvable : $FILE"
	exit 1
fi

if [ $BONUS -eq 1 ]; then
	SRC="$GNL/get_next_line_bonus.c $GNL/get_next_line_utils_bonus.c"
	MODE="-DBONUS"
	echo "mode : bonus"
else
	SRC="$GNL/get_next_line.c $GNL/get_next_line_utils.c"
	MODE=""
	echo "mode : obligatoire"
fi

expected=$(wc -l < "$FILE" | tr -d ' ')
# une dernière ligne sans \n compte aussi pour gnl
[ -n "$(tail -c 1 "$FILE")" ] && expected=$((expected + 1))
echo "fichier : $FILE ($(wc -c < "$FILE" | tr -d ' ') octets, $expected lignes)"
echo

OUT=$(mktemp)
ERR=$(mktemp)
fails=0

for s in $SIZES; do
	label=$(printf "BUFFER_SIZE=%-9s" "$s")
	if ! cc -Wall -Wextra -Werror -O2 -g $MODE -D BUFFER_SIZE=$s -I$GNL \
		test_bible.c $SRC -o test_bible_bin; then
		echo "$label compilation KO"; fails=$((fails + 1)); continue
	fi
	start=$(date +%s.%N)
	./test_bible_bin "$FILE" > "$OUT" 2> "$ERR"
	status=$?
	end=$(date +%s.%N)
	t=$(echo "$end - $start" | bc 2>/dev/null || echo "?")
	lines=$(tail -n 1 "$ERR")
	if [ $status -ne 0 ]; then
		res="KO (crash, code $status)"
	elif ! cmp -s "$FILE" "$OUT"; then
		res="KO (sortie différente : $(cmp "$FILE" "$OUT" 2>&1 | head -1))"
	elif [ "$lines" != "$expected" ]; then
		res="KO ($lines lignes au lieu de $expected)"
	else
		res="OK"
	fi
	[ "$res" = "OK" ] || fails=$((fails + 1))
	printf "%s %-4s %8s lignes  %ss\n" "$label" "$res" "$lines" "$t"

	if [ $MEM -eq 1 ]; then
		if command -v valgrind > /dev/null 2>&1; then
			out=$(valgrind -q --leak-check=full --errors-for-leak-kinds=all \
				--error-exitcode=42 ./test_bible_bin "$FILE" 2>&1 > /dev/null)
			mstatus=$?
		else
			cc -Wall -Wextra -Werror -g -fsanitize=address $MODE \
				-D BUFFER_SIZE=$s -I$GNL test_bible.c $SRC -o test_bible_bin
			out=$(./test_bible_bin "$FILE" 2>&1 > /dev/null)
			mstatus=$?
		fi
		if [ $mstatus -eq 0 ]; then
			echo "                       mémoire OK"
		else
			echo "                       mémoire KO"
			echo "$out" | grep -E "ERROR|SUMMARY|Invalid|definitely|lost" | head -10
			fails=$((fails + 1))
		fi
	fi
done

rm -f "$OUT" "$ERR" test_bible_bin
echo
if [ $fails -eq 0 ]; then
	echo "=> Tout est bon"
else
	echo "=> $fails test(s) KO"
	exit 1
fi
