from sqlalchemy import or_, and_
from ..models.card import Card
import re
import json

class SearchParser:
    def __init__(self):
        self.operators = {
            # Name and text searches
            'n': self._filter_name,  # Short alias
            'name': self._filter_name,
            'fname': self._filter_name,  # fuzzy name search
            'e': self._filter_description,  # Short alias for effect text
            'text': self._filter_description,
            'desc': self._filter_description,
            'effect': self._filter_description,

            # Card type and race
            't': self._filter_card_type,
            'type': self._filter_card_type,
            'f': self._filter_frame_type,  # Short alias
            'frame': self._filter_frame_type,
            'frametype': self._filter_frame_type,
            'r': self._filter_race,  # Short alias
            'race': self._filter_race,
            'monster_type': self._filter_race,
            'tl': self._filter_type_line,  # Short alias
            'typeline': self._filter_type_line,
            'subtype': self._filter_type_line,

            # Attributes and basic stats
            'a': self._filter_attribute,  # Short alias
            'attr': self._filter_attribute,
            'attribute': self._filter_attribute,
            'l': self._filter_level,  # Short alias
            'level': self._filter_level,
            'atk': self._filter_atk,
            'attack': self._filter_atk,
            'def': self._filter_def,
            'defense': self._filter_def,

            # Link and Pendulum specific
            'lr': self._filter_link_rating,  # Short alias
            'link': self._filter_link_rating,
            'lm': self._filter_link_markers,  # Short alias
            'linkmarker': self._filter_link_markers,
            'linkmarker_only': self._filter_link_markers_only,
            's': self._filter_pendulum_scale,  # Short alias
            'scale': self._filter_pendulum_scale,
            'pendulum': self._filter_pendulum_scale,

            # Sets and archetype
            'set': self._filter_set,
            'cardset': self._filter_set,
            'at': self._filter_archetype,  # Short alias
            'archetype': self._filter_archetype,

            # Advanced filtering
            'konami_id': self._filter_konami_id,
            'has_effect': self._filter_has_effect,
            'staple': self._filter_staple,

            # Legacy spell/trap type
            'st': self._filter_spell_trap_type,
            'spell_trap_type': self._filter_spell_trap_type,

            # Format filtering
            'format': self._filter_format,

            # Price filtering
            'p': self._filter_price,  # Short alias
            'price': self._filter_price
        }

    def parse(self, query_string):
        if not query_string.strip():
            return Card.query

        query = Card.query

        # Extract operators and their values
        # Pattern that supports: operator:value, operator:"value with spaces", operator:value\ with\ escaped\ spaces
        pattern = r'(\w+)(?::|=)(?:"([^"]*?)"|([^\s]*(?:\\ \S+)*)|\S+)'

        matches = re.finditer(pattern, query_string)
        operations = []
        spans = []

        # Extract all operators with their values and track their positions
        for match in matches:
            op = match.group(1)
            # Get the value from either quoted group or non-quoted group
            value = match.group(2) if match.group(2) is not None else match.group(3) if match.group(
                3) is not None else match.group(0)[len(op) + 1:]
            # Replace escaped spaces with regular spaces
            value = value.replace('\\ ', ' ')
            operations.append((op, value))
            spans.append((match.start(), match.end()))

        # Extract text not covered by spans for general search
        if spans:
            # Sort spans by start position
            spans.sort(key=lambda x: x[0])

            # Create a list of uncovered text parts
            uncovered = []
            last_end = 0

            for start, end in spans:
                if start > last_end:
                    uncovered.append(query_string[last_end:start].strip())
                last_end = end

            # Add the part after the last span
            if last_end < len(query_string):
                uncovered.append(query_string[last_end:].strip())

            # Join the parts and use for general search
            remaining_text = ' '.join(part for part in uncovered if part)
        else:
            remaining_text = query_string

        # Apply general search for anything not covered by operators
        if remaining_text:
            query = self._filter_name(query, remaining_text)

        # Apply all operator filters
        for op, value in operations:
            if op in self.operators:
                query = self.operators[op](query, value)

        return query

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

# Sorting helper function
def apply_sorting(query, sort_by, sort_dir):
    """Apply sorting to the query based on sort_by field and direction"""

    # Map sort fields to actual model attributes
    sort_mapping = {
        'name': Card.name,
        'card_type': Card.card_type,
        'attribute': Card.attribute,
        'race': Card.race,
        'type_line': Card.type_line,
        'level': Card.level,
        'attack': Card.atk,
        'atk': Card.atk,
        'defense': Card.def_,
        'def': Card.def_,
        'archetype': Card.archetype,
        'frame_type': Card.frame_type,
        'link_rating': Card.link_rating,
        'link': Card.link_rating,
        'pendulum_scale': Card.pendulum_scale,
        'scale': Card.pendulum_scale,
        'spell_trap_type': Card.spell_trap_type,
        'formats': Card.formats,
        'format': Card.formats,  # Alias
        'konami_id': Card.konami_id,
        'has_effect': Card.has_effect,
        'staple': Card.staple,
        'tcg_date': Card.tcg_date,
        'ocg_date': Card.ocg_date,
        'release_date': Card.tcg_date,  # Alias for tcg_date as default release date
        'genesys_points': Card.genesys_points,
        'genesys': Card.genesys_points,  # Alias
        'views': Card.views,
        'popularity': Card.views,  # Alias for views
        'upvotes': Card.upvotes,
        'downvotes': Card.downvotes
    }

    # Default to name if sort_by is not valid
    if sort_by not in sort_mapping:
        sort_by = 'name'

    sort_column = sort_mapping[sort_by]

    # Apply sorting direction
    if sort_dir == 'desc':
        # Handle NULL values by putting them last for descending
        query = query.order_by(sort_column.desc().nullslast())
    else:
        # Handle NULL values by putting them last for ascending
        query = query.order_by(sort_column.asc().nullslast())

    return query