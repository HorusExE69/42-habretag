/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_printf.c                                        :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: habretag <habretag@student.42lyon.fr>      +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/11/18 11:30:04 by habretag          #+#    #+#             */
/*   Updated: 2026/11/22 10:40:14 by habretag         ###   ########lyon.fr   */
/*                                                                            */
/* ************************************************************************** */

#include "ft_printf.h"

static int	tag_print(char c, va_list *args)
{
	if (c == 'd' || c == 'i')
		return (ft_print_nbr(va_arg(*args, int)));
	else if (c == 'c')
		return (ft_print_char(va_arg(*args, int)));
	else if (c == 's')
		return (ft_print_str(va_arg(*args, char *)));
	else if (c == 'p')
		return (ft_print_ptr(va_arg(*args, void *)));
	else if (c == 'u')
		return (ft_print_unsigned(va_arg(*args, unsigned int)));
	else if (c == 'x')
		return (ft_print_hex(va_arg(*args, unsigned int), 0));
	else if (c == 'X')
		return (ft_print_hex(va_arg(*args, unsigned int), 1));
	else if (c == '%')
		return (ft_print_char('%'));
	return (ft_print_char('%') + ft_print_char(c));
}

int	ft_printf(const char *str, ...)
{
	va_list	args;
	int		i;
	int		tot;

	if (!str || write(1, "", 0) < 0)
		return (-1);
	va_start(args, str);
	i = -1;
	tot = 0;
	while (tot >= 0 && str[++i])
	{
		if (str[i] != '%')
			tot += ft_print_char(str[i]);
		else if (str[++i])
			tot += tag_print(str[i], &args);
		else
			tot = -1;
	}
	va_end(args);
	return (tot);
}

/*
#include <stdio.h>
#include <limits.h>

int	main(void)
{
	int		r1;
	int		r2;
	char	*null_str;

	null_str = NULL;
	// Desactive le buffer de printf pour que les sorties ne se melangent pas
	setvbuf(stdout, NULL, _IONBF, 0);
	// %c : un caractere
	r1 = ft_printf("ft : [%c]\n", 'A');
	r2 = printf("std: [%c]\n", 'A');
	printf("ret: %d / %d\n\n", r1, r2);
	// %s : une chaine, puis une chaine NULL (doit afficher "(null)")
	r1 = ft_printf("ft : [%s] [%s]\n", "Hello 42", null_str);
	r2 = printf("std: [%s] [%s]\n", "Hello 42", null_str);
	printf("ret: %d / %d\n\n", r1, r2);
	// %p : adresse d'un pointeur, puis pointeur NULL ("(nil)" sous Linux)
	r1 = ft_printf("ft : [%p] [%p]\n", &r1, NULL);
	r2 = printf("std: [%p] [%p]\n", &r1, NULL);
	printf("ret: %d / %d\n\n", r1, r2);
	// %d et %i : entiers signes, avec les limites INT_MIN / INT_MAX
	r1 = ft_printf("ft : [%d] [%i] [%d] [%d]\n", 0, -42, INT_MIN, INT_MAX);
	r2 = printf("std: [%d] [%i] [%d] [%d]\n", 0, -42, INT_MIN, INT_MAX);
	printf("ret: %d / %d\n\n", r1, r2);
	// %u : non signe (-1 doit donner UINT_MAX)
	r1 = ft_printf("ft : [%u] [%u]\n", 42, -1);
	r2 = printf("std: [%u] [%u]\n", 42, -1);
	printf("ret: %d / %d\n\n", r1, r2);
	// %x et %X : hexadecimal minuscule / majuscule
	r1 = ft_printf("ft : [%x] [%X] [%x]\n", 255, 255, 0);
	r2 = printf("std: [%x] [%X] [%x]\n", 255, 255, 0);
	printf("ret: %d / %d\n\n", r1, r2);
	// %% : affiche un signe pourcent
	r1 = ft_printf("ft : [%%]\n");
	r2 = printf("std: [%%]\n");
	printf("ret: %d / %d\n\n", r1, r2);
	// Chaine vide : doit retourner 0
	r1 = ft_printf("");
	r2 = printf("");
	printf("ret chaine vide: %d / %d\n", r1, r2);
	return (0);
}
*/
