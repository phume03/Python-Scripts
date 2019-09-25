#! /usr/lib/env python3.5
"""
 ML: Space Invaders Bot
 Modified the introduction to gym script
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
