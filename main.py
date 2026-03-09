from simulation import generate_preferences
from voting_rules import plurality_voting, borda_count, approval_voting
from visualization import plot_results


candidates = ['A', 'B', 'C', 'D']
num_voters = 20


preferences = generate_preferences(num_voters, candidates)


p_winner, p_votes = plurality_voting(preferences, candidates)
b_winner, b_scores = borda_count(preferences, candidates)
a_winner, a_votes = approval_voting(preferences, candidates)


print("Plurality Winner:", p_winner)
print("Votes:", p_votes)
plot_results(p_votes, "Plurality Voting Results")

print("\nBorda Winner:", b_winner)
print("Scores:", b_scores)
plot_results(b_scores, "Borda Count Voting Results")

print("\nApproval Winner:", a_winner)
print("Votes:", a_votes)
plot_results(a_votes, "Approval Voting Results")