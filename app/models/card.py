from .. import db

class Card(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False, index=True)
    card_type = db.Column(db.String(50), nullable=False, index=True)  # Monster, Spell, Trap
    attribute = db.Column(db.String(20), index=True)  # DARK, LIGHT, etc.
    monster_type = db.Column(db.String(50), index=True)  # Spellcaster, Dragon, etc.
    level = db.Column(db.Integer, index=True)
    atk = db.Column(db.Integer)
    def_ = db.Column(db.Integer, name="def")  # Using name="def" to avoid Python keyword
    spell_trap_type = db.Column(db.String(50), index=True)  # Continuous, Quick-Play, etc.
    description = db.Column(db.Text, nullable=False)
    image_url = db.Column(db.String(255))
    archetype = db.Column(db.String(100), index=True)  # Blue-Eyes, Dark Magician, etc.

    # Additional YuGiOh Pro API fields
    konami_id = db.Column(db.Integer, index=True)
    race = db.Column(db.String(50), index=True)  # Same as monster_type but matches API naming
    frame_type = db.Column(db.String(20),
                           index=True)  # Card frame type (normal, effect, fusion, synchro, xyz, pendulum, link, etc.)
    type_line = db.Column(db.String(100),
                          index=True)  # Full type line from API (e.g., "Flip Effect Monster", "Gemini Effect Monster")
    link_rating = db.Column(db.Integer, index=True)  # For Link monsters
    link_markers = db.Column(db.String(200))  # Comma-separated link marker positions
    pendulum_scale = db.Column(db.Integer, index=True)  # For Pendulum monsters
    card_sets = db.Column(db.Text)  # JSON string of sets this card appears in
    banlist_info = db.Column(db.Text)  # JSON string of banlist status
    card_prices = db.Column(db.Text)  # JSON string of price information
    misc_info = db.Column(db.Text)  # JSON string for additional API info
    has_effect = db.Column(db.Boolean, default=True, index=True)  # Boolean for effect vs non-effect
    staple = db.Column(db.Boolean, default=False, index=True)  # Staple card indicator
    tcg_date = db.Column(db.Date, index=True)  # TCG release date
    ocg_date = db.Column(db.Date, index=True)  # OCG release date
    genesys_points = db.Column(db.Integer, default=0, index=True)  # Genesys tournament points
    beta_name = db.Column(db.String(255))  # Beta/alternate name
    views = db.Column(db.Integer, default=0)  # Total views
    views_week = db.Column(db.Integer, default=0)  # Weekly views
    upvotes = db.Column(db.Integer, default=0)  # Community upvotes
    downvotes = db.Column(db.Integer, default=0)  # Community downvotes
    formats = db.Column(db.Text)  # JSON string of supported formats
    treated_as = db.Column(db.String(255))  # Treated as (alternate identity)
    md_rarity = db.Column(db.String(50))  # Master Duel rarity

    def __repr__(self):
        return f'<Card {self.name}>'

    def to_dict(self):
        result = {
            'id': self.id,
            'name': self.name,
            'card_type': self.card_type,
            'frame_type': self.frame_type,
            'type_line': self.type_line,
            'description': self.description,
            'image_url': self.image_url,
            'archetype': self.archetype,
            'konami_id': self.konami_id,
            'race': self.race,
            'has_effect': self.has_effect,
            'staple': self.staple
        }

        if self.card_type == 'Monster':
            result.update({
                'attribute': self.attribute,
                'monster_type': self.monster_type,
                'level': self.level,
                'atk': self.atk,
                'def': self.def_,
                'link_rating': self.link_rating,
                'link_markers': self.link_markers,
                'pendulum_scale': self.pendulum_scale
            })
        elif self.card_type in ['Spell', 'Trap']:
            result['spell_trap_type'] = self.spell_trap_type

        return result
