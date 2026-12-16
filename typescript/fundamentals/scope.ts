const player_level = 5;

function calculate_health(modifier: number) {
    return player_level * modifier;
}

function calculate_primary_stat(base_stat: number, modifier: number) {
    return base_stat + modifier + player_level;
}

console.log(calculate_health(10)); // Output: 50
console.log(calculate_primary_stat(15, 5)); // Output: 25