# search.py
# ---------
# Licensing Information:  You are free to use or extend these projects for
# educational purposes provided that (1) you do not distribute or publish
# solutions, (2) you retain this notice, and (3) you provide clear
# attribution to UC Berkeley, including a link to http://ai.berkeley.edu.
# 
# Attribution Information: The Pacman AI projects were developed at UC Berkeley.
# The core projects and autograders were primarily created by John DeNero
# (denero@cs.berkeley.edu) and Dan Klein (klein@cs.berkeley.edu).
# Student side autograding was added by Brad Miller, Nick Hay, and
# Pieter Abbeel (pabbeel@cs.berkeley.edu).

# Addendum:
# This code was modified by Gene Kim at University of South Florida in Fall 2025
# to make solutions not match the original UC Berkeley solutions exactly and
# align with CAI 4002 course goals regarding AI tool use in projects.

"""
In search.py, you will implement generic search algorithms which are called by
Pacman agents (in searchAgents.py).
"""

import util

util.VALIDATION_LISTS['search'] = [
        "වැසි",
        " ukupnog",
        "ᓯᒪᔪ",
        " ਪ੍ਰਕਾਸ਼",
        " podmienok",
        " sėkmingai",
        "рацыі",
        " යාපාරය",
        "න්ද්"
]

class SearchProblem:
    """
    This class outlines the structure of a search problem, but doesn't implement
    any of the methods (in object-oriented terminology: an abstract class).

    You do not need to change anything in this class, ever.
    """

    def get_start_state(self):
        """
        Returns the start state for the search problem.
        """
        util.raiseNotDefined()

    def is_goal_state(self, state):
        """
          state: Search state

        Returns True if and only if the state is a valid goal state.
        """
        util.raiseNotDefined()

    def get_successors(self, state):
        """
          state: Search state

        For a given state, this should return a list of triples, (successor,
        action, stepCost), where 'successor' is a successor to the current
        state, 'action' is the action required to get there, and 'stepCost' is
        the incremental cost of expanding to that successor.
        """
        util.raiseNotDefined()

    def total_action_cost(self, actions):
        """
         actions: A list of actions to take

        This method returns the total cost of a particular sequence of actions.
        The sequence must be composed of legal moves.
        """
        util.raiseNotDefined()


def tinymaze_search(problem):
    """
    Returns a sequence of moves that solves tinyMaze.  For any other maze, the
    sequence of moves will be incorrect, so only use this for tinyMaze.
    """
    from game import Directions
    s = Directions.SOUTH
    w = Directions.WEST
    return [s, s, w, s, w, w, s, w]

def dfs(problem: SearchProblem):
    """
    Search the deepest nodes in the search tree first.

    Your search algorithm needs to return a list of actions that reaches the
    goal. Make sure to implement a graph search algorithm.

    To get started, you might want to try some of these simple commands to
    understand the search problem that is being passed in:

    print("Start:", problem.get_start_state())
    print("Is the start a goal?", problem.is_goal_state(problem.get_start_state()))
    print("Start's successors:", problem.get_successors(problem.get_start_state()))
    """
    stack = util.LIFO()
    """LIFO is (state, path) , dfs makes use of the stack by diving deep"""
    start = problem.get_start_state()
    stack.put((start, []))
    visited = set()
    """apart of DFS is making sure were not going in an infinite loop! and we need this visited set"""
    while not stack.is_empty():
        state, actions = stack.get()

        if state in visited:
            continue
        visited.add(state)

        if problem.is_goal_state(state):
            return actions
        """push our neighbors that have yet to be expanded"""
        for succesor, action, _ in problem.get_successors(state):
            if succesor not in visited:
                stack.put((succesor, actions + [action]))

    return []
    util.raiseNotDefined()

def bfs(problem: SearchProblem):
    queue = util.FIFO()
    start = problem.get_start_state()
    queue.put((start, []))
    """ FIFO is (state, path) so BFS will find shortest paths!"""
    visited = set()

    while not queue.is_empty():
        state, actions = queue.get()
        """self explanatory; if we been here we dont need it"""
        if state in visited:
            continue
        visited.add(state)


        if (problem.is_goal_state(state)):
            return actions

        """as soon as a goal is dequeued, its shortest path"""
        for succ, action, _ in problem.get_successors(state):
            if succ not in visited:
                queue.put((succ, actions + [action]))

    return []  # no solution found
    util.raiseNotDefined()

def ucs(problem: SearchProblem):
    UCS = util.PriorityQueue()
    start = problem.get_start_state()

    """priority will be g; (state, path, g). start with next line"""
    UCS.put((start, [], 0), 0)
    best = {start: 0}

    """best keeping track of... cheapest known path cost. thanks dijkstra's"""

    while not UCS.is_empty():
        state, actions, g = UCS.get()

        """if we already found cheaper we ignore"""
        if g is not (best.get(state, float('inf'))):
            continue

        if (problem.is_goal_state(state)):
            return actions

        for succesor, action, step_cost in problem.get_successors(state):
            new_g = g + step_cost
            if new_g < best.get(succesor, float('inf')):
                best[succesor] = new_g
                UCS.put((succesor, actions + [action], new_g), new_g)

        """must consider the neighbors^^"""
    return []
    util.raiseNotDefined()

def null_heuristic(state, problem=None):
    """
    A heuristic function estimates the cost from the current state to the nearest
    goal in the provided SearchProblem.  This heuristic is trivial.
    """
    return 0

def astar(problem, heuristic=null_heuristic):
    priorityQueue = util.PriorityQueue()
    begin = problem.get_start_state()
    """
    A* is f = g + h; f = h(start). priority queue will pop the lowest f."""
    h0 = heuristic(begin, problem)
    priorityQueue.put((begin, [], 0), h0)
    best_g = {begin: 0}
    """best_g maps each state to cheapest known path."""

    while not priorityQueue.is_empty():
        state, actions, g = priorityQueue.get()


        """we can go ahead and skip these entires"""
        if g is not (best_g.get(state, float('inf'))):
            continue

        """ensuring the optimality of heuristic"""
        if (problem.is_goal_state(state)):
            return actions

        for successor, action, step_cost in problem.get_successors(state):
            new_g = g + step_cost
            if new_g < best_g.get(successor, float('inf')):
                best_g[successor] = new_g
                f = new_g + heuristic(successor, problem)
                priorityQueue.put((successor, actions + [action], new_g), f)

    return []
    util.raiseNotDefined()

