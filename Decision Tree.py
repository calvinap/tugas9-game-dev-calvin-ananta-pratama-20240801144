class ActionNode:
    def __init__(self, action_name):
        self.action_name = action_name

    def evaluate(self, state):
        return self.action_name


class DecisionNode:
    def __init__(self, condition_fn, true_branch, false_branch):
        self.condition_fn = condition_fn
        self.true_branch = true_branch
        self.false_branch = false_branch

    def evaluate(self, state):
        if self.condition_fn(state):
            return self.true_branch.evaluate(state)
        return self.false_branch.evaluate(state)


# Action Nodes
act_heal = ActionNode("HEAL")
act_retreat = ActionNode("RETREAT")
act_attack = ActionNode("ATTACK")
act_scavenge = ActionNode("SCAVENGE_RESOURCES")
act_patrol = ActionNode("PATROL")

# Decision Nodes
ammo_check = DecisionNode(lambda s: s["ammo"] > 0, act_attack, act_retreat)
enemy_check = DecisionNode(lambda s: s["enemy_distance"] < 15, ammo_check, act_patrol)
hunger_check = DecisionNode(lambda s: s["hunger"] > 70, act_scavenge, enemy_check)
medkit_check = DecisionNode(lambda s: s["medkits"] > 0, act_heal, act_retreat)
root_hp_check = DecisionNode(lambda s: s["hp"] < 30, medkit_check, hunger_check)

# Pengujian
npc_state = {"hp": 25, "medkits": 1, "hunger": 40, "enemy_distance": 8, "ammo": 10}
print("Decision Tree Result:", root_hp_check.evaluate(npc_state))