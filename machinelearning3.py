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
import gym
import random
global g_num
num_episodes = 10

def game(x):
  # == Create Game Environment ==
  env = ""
  if x==1:
    env = gym.make('CartPole-v0')
    pass
  elif x==5:
    random.seed(0)
    env = gym.make('SpaceInvaders-v0')
    pass
  else:
    # 2 env = gym.make('MountainCar-v0')
    # 3 env = gym.make('MsPacman-v0')
    # 4 env = gym.make('Hopper-v1')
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
  elif x==5:
    #
    env.seed(0)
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
    # 2, 3, 4
    pass

  return None

def main(x):
  env = game(x)
  loop(x, env)
  return None

if __name__=='__main__':
  g_num=5
  main(g_num)
  pass
