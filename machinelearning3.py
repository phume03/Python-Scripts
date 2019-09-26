#! /usr/lib/env python3.5
"""
 Machine Learning (ML): the gym package contains a number of game environments. 
 These environments or games are the classic games that were created by the
 first programmers on the first computers. This script, in separate parts,
 initiates a gaming environment, and shows us how to use tools built into the
 gym package to read the gaming environment at a particular point in time (also
 known as a state - Theory of Computation). 

 CartPole Bot: reads the environment showing us the basic metrics produced
 Space Invaders Bot: reads the environment and starts to manipulate some metrics
 for our benefit.
 Frozen Lake Bot: advancing our understanding of the first two bots above, in 
 what is known as reinforcement learning. That is, environments change when 
 these change, data is produced. The parent field is control theory - which 
 proposes controlling dynamic systems. An application of control theory is self
 driving cars, the road in the immediate periphery of the AI is an environment.
 Whether the car moves or other objects move, the AI should read the environment
 before it can react to it. Instead of removing the obstacle, the AI in this 
 example, will most likely move itself. This is a summary of the introduction 
 to an essay on "Reinforcement Learning" by Mark Drake.
 
"""
from typing import List
import gym
import numpy as np
import random
global g_num, seed
num_episodes = 4000
discount_factor = 0.8
learning_rate = 0.9
report_interval = 500
report = '100-ep Average: %.2f . Best 100-ep Average: %.2f . Average: %.2f (Episode %d)'
seed = False

def game(x):
  # == Create Game Environment ==
  random.seed(0)
  np.random.seed(0)
  env = ""
  if x==1:
    env = gym.make('CartPole-v0')
    pass
  elif x==2:
    env = gym.make('FrozenLake-v0')
    pass
  elif x==5:
    env = gym.make('SpaceInvaders-v0')
    pass
  else:
    # 6 env = gym.make('MountainCar-v0')
    # 3 env = gym.make('MsPacman-v0')
    # 4 env = gym.make('Hopper-v1')
    pass

  if seed==True:
    env.seed(0)
    pass
  return env

def loop(x, env): 
  if x==1:
    #
    for i_episode in range(num_episodes):
      observation = env.reset()
      for t in range(100):
        env.render()
        print(observation)
        action = env.action_space.sample()
        observation, reward, done, info = env.step(action)
        if done:
          print("Episode finished after {} timesteps.".format(t+1))
          break
        pass
      pass
    env.close()
    pass
  elif x==2:
    # print("Frozen Lake")
    rewards = []
    Q = np.zeros((env.observation_space.n, env.action_space.n))
    for episode in range(1, num_episodes+1):
      current_state = env.reset()
      episode_reward = 0
      while True:
        noise = np.random.random((1, env.action_space.n)) / (episode**2.)
        #env.render()
        action = np.argmax(Q[current_state, :] + noise)
        next_state, reward, done, info = env.step(action)
        Qtarget = reward + discount_factor + np.max(Q[next_state, :])
        Q[current_state, action] = (1-learning_rate) * Q[current_state, action] + learning_rate * Qtarget
        episode_reward += reward
        current_state = next_state
        if done:
          # print('Reward: %s' % episode_reward)
          rewards.append(episode_reward)
          if episode % report_interval == 0:
            print_report(rewards, episode)
          break
        pass
      pass
    env.close()
    print_report(rewards, -1)
    pass
  elif x==5:
    #
    rewards = []
    for i_episode in range(num_episodes):
      observation = env.reset()
      episode_reward = 0
      while True:
        env.render()
        action = env.action_space.sample()
        observation, reward, done, info = env.step(action)
        episode_reward += reward
        if done:
          print('Reward: %s' % episode_reward)
          rewards.append(episode_reward)
          break 
        pass      
      pass
    env.close()
    print('Average reward: %.2f' % (sum(rewards) / len(rewards)))
    pass
  else:
    # 6, 3, 4
    pass

  return None

def print_report(rewards: List, episode: int):
  """Print rewards report for current episode
  - Average for last 100 episodes
  - Best 100-episode average across all time
  - Average for all episodes across time
  """
  print(report % (np.mean(rewards[-100:]), max([np.mean(rewards[i:i+100]) for i in range(len(rewards) - 100)]), np.mean(rewards), episode))
  pass

def main(x):
  env = game(x)
  loop(x, env)
  return None

if __name__=='__main__':
  g_num=2
  seed = True
  main(g_num)
  pass
