def _filter_name(self, query, value):
    return query.filter(Card.name.ilike(f'%{value}%'))


def _filter_card_type(self, query, value):
    value = value.capitalize()
    if value in ['Monster', 'Spell', 'Trap']:
        return query.filter(Card.card_type == value)
    return query


def _filter_frame_type(self, query, value):
    value = value.lower()
    # Map common search terms to frame types
    frame_mapping = {
        'normal': 'normal',
        'effect': 'effect',
        'fusion': 'fusion',
        'synchro': 'synchro',
        'xyz': 'xyz',
        'pendulum': 'pendulum',  # This will match any pendulum variant
        'link': 'link',
        'ritual': 'ritual',
        'token': 'token',
        'skill': 'skill',
        'spell': 'spell',
        'trap': 'trap'
    }

    if value in frame_mapping:
        if value == 'pendulum':
            # Handle pendulum variants (effect_pendulum, normal_pendulum, etc.)
            return query.filter(Card.frame_type.ilike(f'%{value}%')).filter(Card.frame_type.isnot(None))
        else:
            return query.filter(Card.frame_type == frame_mapping[value]).filter(Card.frame_type.isnot(None))
    return query


def _filter_monster_type(self, query, value):
    value = value.capitalize()
    return query.filter(Card.monster_type.ilike(f'%{value}%'))


def _filter_attribute(self, query, value):
    value = value.upper()
    return query.filter(Card.attribute == value)


def _filter_level(self, query, value):
    try:
        if value.startswith('>='):
            level = int(value[2:])
            return query.filter(Card.level >= level)
        elif value.startswith('<='):
            level = int(value[2:])
            return query.filter(Card.level <= level)
        elif value.startswith('>'):
            level = int(value[1:])
            return query.filter(Card.level > level)
        elif value.startswith('<'):
            level = int(value[1:])
            return query.filter(Card.level < level)
        elif value.startswith('='):
            level = int(value[1:])
            return query.filter(Card.level == level)
        else:
            level = int(value)
            return query.filter(Card.level == level)
    except ValueError:
        return query


def _filter_atk(self, query, value):
    try:
        if value.startswith('>='):
            atk = int(value[2:])
            return query.filter(Card.atk >= atk)
        elif value.startswith('<='):
            atk = int(value[2:])
            return query.filter(Card.atk <= atk)
        elif value.startswith('>'):
            atk = int(value[1:])
            return query.filter(Card.atk > atk)
        elif value.startswith('<'):
            atk = int(value[1:])
            return query.filter(Card.atk < atk)
        elif value.startswith('='):
            atk = int(value[1:])
            return query.filter(Card.atk == atk)
        else:
            atk = int(value)
            return query.filter(Card.atk == atk)
    except ValueError:
        return query


def _filter_def(self, query, value):
    try:
        if value.startswith('>='):
            def_ = int(value[2:])
            return query.filter(Card.def_ >= def_)
        elif value.startswith('<='):
            def_ = int(value[2:])
            return query.filter(Card.def_ <= def_)
        elif value.startswith('>'):
            def_ = int(value[1:])
            return query.filter(Card.def_ > def_)
        elif value.startswith('<'):
            def_ = int(value[1:])
            return query.filter(Card.def_ < def_)
        elif value.startswith('='):
            def_ = int(value[1:])
            return query.filter(Card.def_ == def_)
        else:
            def_ = int(value)
            return query.filter(Card.def_ == def_)
    except ValueError:
        return query


def _filter_description(self, query, value):
    return query.filter(Card.description.ilike(f'%{value}%'))


def _filter_spell_trap_type(self, query, value):
    value = value.capitalize()
    return query.filter(Card.spell_trap_type.ilike(f'%{value}%'))


def _filter_archetype(self, query, value):
    return query.filter(Card.archetype.ilike(f'%{value}%'))


# New filter methods for expanded API parameters
def _filter_race(self, query, value):
    return query.filter(Card.race.ilike(f'%{value}%')).filter(Card.race.isnot(None))


def _filter_type_line(self, query, value):
    return query.filter(Card.type_line.ilike(f'%{value}%')).filter(Card.type_line.isnot(None))


def _filter_link_rating(self, query, value):
    try:
        if value.startswith('>='):
            rating = int(value[2:])
            return query.filter(Card.link_rating >= rating).filter(Card.link_rating.isnot(None))
        elif value.startswith('<='):
            rating = int(value[2:])
            return query.filter(Card.link_rating <= rating).filter(Card.link_rating.isnot(None))
        elif value.startswith('>'):
            rating = int(value[1:])
            return query.filter(Card.link_rating > rating).filter(Card.link_rating.isnot(None))
        elif value.startswith('<'):
            rating = int(value[1:])
            return query.filter(Card.link_rating < rating).filter(Card.link_rating.isnot(None))
        elif value.startswith('='):
            rating = int(value[1:])
            return query.filter(Card.link_rating == rating).filter(Card.link_rating.isnot(None))
        else:
            rating = int(value)
            return query.filter(Card.link_rating == rating).filter(Card.link_rating.isnot(None))
    except ValueError:
        return query


def _filter_link_markers(self, query, value):
    # Token-boundary matching for AND logic (card must contain all specified markers)
    raw_markers = [m.strip() for m in value.split(',') if m.strip()]
    result_query = query.filter(Card.link_markers.isnot(None))

    for raw in raw_markers:
        token = raw.replace(' ', '-').strip()
        token = token.title()
        # Match token at boundaries in comma-separated stored field (start, middle, end, only)
        cond = or_(
            Card.link_markers.ilike(f'{token},%'),
            Card.link_markers.ilike(f'%,{token},%'),
            Card.link_markers.ilike(f'%,{token}'),
            Card.link_markers.ilike(token)
        )
        result_query = result_query.filter(cond)

    return result_query


def _filter_link_markers_only(self, query, value):
    # Exact set equality (order-insensitive) for link markers
    # Normalize stored and requested tokens to Title-case hyphen-separated
    requested = [m.strip() for m in value.split(',') if m.strip()]
    requested_norm = sorted([m.replace(' ', '-').title() for m in requested])

    # We'll filter by checking normalized stored representations.
    # Build SQL that normalizes the stored string (split by comma) is DB-specific; instead, apply Python-side filtering
    # Fallback: filter rows where link_markers is not null and then perform additional filtering in Python after query
    base = query.filter(Card.link_markers.isnot(None))

    # Fetch candidate ids that have all requested tokens (simple superset test using token-boundary matching)
    candidates = base.filter(
        and_(*[
            or_(
                Card.link_markers.ilike(f'{t},%'),
                Card.link_markers.ilike(f'%,{t},%'),
                Card.link_markers.ilike(f'%,{t}'),
                Card.link_markers.ilike(t)
            ) for t in requested_norm
        ])
    ).all()

    # Collect ids where the normalized stored set exactly equals requested_norm
    matching_ids = []
    for c in candidates:
        stored = c.link_markers or ''
        tokens = [t.strip() for t in stored.split(',') if t.strip()]
        tokens_norm = sorted([t.replace(' ', '-').title() for t in tokens])
        if tokens_norm == requested_norm:
            matching_ids.append(c.id)

    if not matching_ids:
        # No matches; return a query that yields zero results
        return query.filter(Card.id == -1)

    return query.filter(Card.id.in_(matching_ids))


def _filter_pendulum_scale(self, query, value):
    try:
        if value.startswith('>='):
            scale = int(value[2:])
            return query.filter(Card.pendulum_scale >= scale).filter(Card.pendulum_scale.isnot(None))
        elif value.startswith('<='):
            scale = int(value[2:])
            return query.filter(Card.pendulum_scale <= scale).filter(Card.pendulum_scale.isnot(None))
        elif value.startswith('>'):
            scale = int(value[1:])
            return query.filter(Card.pendulum_scale > scale).filter(Card.pendulum_scale.isnot(None))
        elif value.startswith('<'):
            scale = int(value[1:])
            return query.filter(Card.pendulum_scale < scale).filter(Card.pendulum_scale.isnot(None))
        elif value.startswith('='):
            scale = int(value[1:])
            return query.filter(Card.pendulum_scale == scale).filter(Card.pendulum_scale.isnot(None))
        else:
            scale = int(value)
            return query.filter(Card.pendulum_scale == scale).filter(Card.pendulum_scale.isnot(None))
    except ValueError:
        return query


def _filter_set(self, query, value):
    # Search within JSON field for set information
    return query.filter(Card.card_sets.ilike(f'%{value}%')).filter(Card.card_sets.isnot(None))


def _filter_konami_id(self, query, value):
    try:
        konami_id = int(value)
        return query.filter(Card.konami_id == konami_id).filter(Card.konami_id.isnot(None))
    except ValueError:
        return query


def _filter_has_effect(self, query, value):
    value = value.lower()
    if value in ['true', '1', 'yes']:
        return query.filter(Card.has_effect == True)
    elif value in ['false', '0', 'no']:
        return query.filter(Card.has_effect == False)
    return query


def _filter_staple(self, query, value):
    value = value.lower()
    if value in ['true', '1', 'yes']:
        return query.filter(Card.staple == True)
    elif value in ['false', '0', 'no']:
        return query.filter(Card.staple == False)
    return query


def _filter_format(self, query, value):
    # Search within JSON field for format information
    return query.filter(Card.formats.ilike(f'%{value}%')).filter(Card.formats.isnot(None))


def _filter_price(self, query, value):
    # Filter by TCGPlayer price from card_prices JSON field
    # This requires fetching all cards and filtering in Python since we need to parse JSON
    try:
        # Parse the operator and price value
        if value.startswith('>='):
            operator = '>='
            price = float(value[2:])
        elif value.startswith('<='):
            operator = '<='
            price = float(value[2:])
        elif value.startswith('>'):
            operator = '>'
            price = float(value[1:])
        elif value.startswith('<'):
            operator = '<'
            price = float(value[1:])
        elif value.startswith('='):
            operator = '='
            price = float(value[1:])
        else:
            operator = '='
            price = float(value)

        # Get all cards that have price data
        cards_with_prices = query.filter(Card.card_prices.isnot(None)).all()

        # Filter in Python by parsing JSON
        matching_ids = []
        for card in cards_with_prices:
            try:
                prices = json.loads(card.card_prices) if card.card_prices else {}
                tcg_price = float(prices.get('tcgplayer_price', 0))

                # Include cards with $0 price in comparisons
                if operator == '>=' and tcg_price >= price:
                    matching_ids.append(card.id)
                elif operator == '<=' and tcg_price <= price:
                    matching_ids.append(card.id)
                elif operator == '>' and tcg_price > price:
                    matching_ids.append(card.id)
                elif operator == '<' and tcg_price < price:
                    matching_ids.append(card.id)
                elif operator == '=' and abs(tcg_price - price) < 0.01:  # Use small epsilon for float comparison
                    matching_ids.append(card.id)
            except (json.JSONDecodeError, ValueError, TypeError):
                continue

        if not matching_ids:
            # Return empty query
            return query.filter(Card.id == -1)

        return query.filter(Card.id.in_(matching_ids))

    except ValueError:
        return query