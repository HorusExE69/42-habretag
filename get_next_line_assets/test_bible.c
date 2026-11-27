/*
** Lit un fichier ligne par ligne avec get_next_line et réécrit chaque ligne
** sur la sortie standard. Si gnl est correct, la sortie est identique au
** fichier d'origine (vérifié par test_bible.sh avec cmp).
** Le nombre de lignes lues est affiché sur stderr.
**
**   ./test_bible_bin ../get_next_line/bible.txt > sortie.txt
*/

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <fcntl.h>
#include <unistd.h>
#ifdef BONUS
# include "get_next_line_bonus.h"
#else
# include "get_next_line.h"
#endif

int	main(int argc, char **argv)
{
	int		fd;
	char	*line;
	long	count;

	if (argc != 2)
	{
		fprintf(stderr, "usage: %s fichier\n", argv[0]);
		return (2);
	}
	fd = open(argv[1], O_RDONLY);
	if (fd < 0)
	{
		perror(argv[1]);
		return (2);
	}
	count = 0;
	line = get_next_line(fd);
	while (line)
	{
		fwrite(line, 1, strlen(line), stdout);
		free(line);
		count++;
		line = get_next_line(fd);
	}
	close(fd);
	fprintf(stderr, "%ld\n", count);
	return (0);
}
