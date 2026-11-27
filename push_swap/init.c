/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   init.c                                             :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: habretag <habretag@student.42lyon.fr>      +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/11/11 14:09:15 by habretag          #+#    #+#             */
/*   Updated: 2026/11/18 17:54:49 by habretag         ###   ########lyon.fr   */
/*                                                                            */
/* ************************************************************************** */

#include "push_swap.h"

t_stack	*init_rank_stack(int *normalized, int size)
{
	t_stack	*a;

	a = malloc(sizeof(t_stack));
	if (!a)
		return (NULL);
	a->stack = normalized;
	a->size = size;
	return (a);
}

t_stack	*init_stack_b(int capacity)
{
	t_stack	*b;

	b = malloc(sizeof(t_stack));
	if (!b)
		return (NULL);
	b->stack = malloc(sizeof(int) * capacity);
	if (!b->stack)
		return (free(b), NULL);
	b->size = 0;
	return (b);
}

t_result	*init_result(int size)
{
	t_result	*res;
	int			capacity;

	res = malloc(sizeof(t_result));
	if (!res)
		return (NULL);
	capacity = size * size + 2 * size;
	res->ope = calloc((size_t)capacity, sizeof(t_operators));
	if (!res->ope)
	{
		free(res);
		return (NULL);
	}
	res->nb = 0;
	return (res);
}
