import matplotlib.pyplot as plt

def plot_results(votes, title):
    candidates = list(votes.keys())
    vote_counts = list(votes.values())

    plt.bar(candidates, vote_counts)
    plt.title(title)
    plt.xlabel("Candidates")
    plt.ylabel("Votes / Score")
    plt.show()