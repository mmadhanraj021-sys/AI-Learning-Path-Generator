
import numpy as np
import random

class QLearning:

    def __init__(self, states, actions):
        self.states = states
        self.actions = actions

        self.q_table = np.zeros(
            (len(states), len(actions))
        )

        self.learning_rate = 0.1
        self.discount_factor = 0.9
        self.epsilon = 0.2

    def choose_action(self, state):

        if random.random() < self.epsilon:
            return random.choice(self.actions)

        state_index = self.states.index(state)

        best_action = np.argmax(
            self.q_table[state_index]
        )

        return self.actions[best_action]

    def learn(self, state, action, reward, next_state):

        state_index = self.states.index(state)
        next_state_index = self.states.index(next_state)
        action_index = self.actions.index(action)

        old_value = self.q_table[
            state_index, action_index
        ]

        future_value = np.max(
            self.q_table[next_state_index]
        )

        new_value = old_value + self.learning_rate * (
            reward + self.discount_factor * future_value
            - old_value
        )

        self.q_table[
            state_index, action_index
        ] = new_value

