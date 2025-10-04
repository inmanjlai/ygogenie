from flask import blueprints, jsonify
from .. import db
import json

helper_bp = blueprints.Blueprint('helper', __name__)

@helper_bp.route('/api/dropdown-data')
def dropdown_data():
    """API endpoint to provide dropdown options for the advanced search form"""
    # Get distinct races (filter out empty strings and clean data)
    races = db.session.execute(
        db.text("SELECT DISTINCT race FROM card WHERE race IS NOT NULL AND race != '' AND LENGTH(race) < 50 ORDER BY race")
    ).scalars().all()

    # Get distinct spell/trap types
    spell_trap_types = db.session.execute(
        db.text("SELECT DISTINCT spell_trap_type FROM card WHERE spell_trap_type IS NOT NULL AND spell_trap_type != '' ORDER BY spell_trap_type")
    ).scalars().all()

    # Get distinct archetypes (limit to reasonable length, exclude empty, and filter out fragments starting with dash)
    archetypes = db.session.execute(
        db.text("SELECT DISTINCT archetype FROM card WHERE archetype IS NOT NULL AND archetype != '' AND LENGTH(archetype) < 100 AND archetype NOT LIKE '-%' AND LENGTH(archetype) > 2 ORDER BY archetype")
    ).scalars().all()

    # Get distinct frame types
    frame_types = db.session.execute(
        db.text("SELECT DISTINCT frame_type FROM card WHERE frame_type IS NOT NULL ORDER BY frame_type")
    ).scalars().all()

    # Classify races server-side: keep a whitelist of known monster races to populate the Monster Type dropdown
    known_monster_races = {
        'aqua','beast','beast-warrior','creator god','cyberse','dinosaur','divine-beast','dragon',
        'fairy','fiend','fish','insect','machine','plant','psychic','pyro','reptile','rock',
        'sea serpent','spellcaster','thunder','warrior','winged beast','wyrm','zombie'
    }

    monster_races = []
    skill_races = []
    other_races = []

    for r in races:
        if not r:
            continue
        r_norm = r.strip().lower()
        if 'skill' in r_norm:
            skill_races.append(r)
        else:
            # Normalize common separators for comparison
            r_key = r_norm.replace('_', ' ').replace('-', ' ').strip()
            if r_key in known_monster_races:
                monster_races.append(r)
            else:
                other_races.append(r)

    # Extract monster subtypes from type_line field
    type_lines = db.session.execute(
        db.text("SELECT DISTINCT type_line FROM card WHERE type_line IS NOT NULL AND type_line != '' AND card_type = 'Monster' ORDER BY type_line")
    ).scalars().all()

    # Extract subtypes from type_line (e.g., "Flip Effect Monster" -> "Flip")
    monster_subtypes = set()
    for type_line in type_lines:
        if type_line:
            # Split by spaces and look for subtype keywords
            words = type_line.split()
            for word in words:
                word_lower = word.lower()
                # Check if it's a known monster subtype (not "Effect" or "Monster")
                if word_lower in ['flip', 'gemini', 'spirit', 'union', 'toon', 'tuner']:
                    monster_subtypes.add(word)

    monster_subtypes = sorted(list(monster_subtypes))

    # Extract available formats from the database
    format_results = db.session.execute(
        db.text("SELECT DISTINCT formats FROM card WHERE formats IS NOT NULL AND formats != ''")
    ).scalars().all()

    all_formats = set()
    for formats_json in format_results:
        try:
            formats_list = json.loads(formats_json)
            all_formats.update(formats_list)
        except (json.JSONDecodeError, TypeError):
            pass

    formats = sorted(list(all_formats))

    # Static data that doesn't change
    card_types = ['Monster', 'Spell', 'Trap']
    attributes = ['DARK', 'LIGHT', 'EARTH', 'FIRE', 'WATER', 'WIND', 'DIVINE']

    return jsonify({
        'card_types': card_types,
        'frame_types': frame_types,
        'attributes': attributes,
        'races': races,
        'monster_races': monster_races,
        'skill_races': skill_races,
        'other_races': other_races,
        'monster_subtypes': monster_subtypes,
        'spell_trap_types': spell_trap_types,
        'archetypes': archetypes,
        'formats': formats
    })