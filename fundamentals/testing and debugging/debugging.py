def take_magic_damage(health, resist, amp, spell_power):
    total_damage = spell_power * amp
    resist_damage = total_damage - resist
    new_health = health - resist_damage
    return new_health


if __name__ == "__main__":
    new_health = take_magic_damage(100, 20, 1.5, 50)
    print(f"New health after taking magic damage: {new_health}")