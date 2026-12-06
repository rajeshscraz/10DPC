skill = {"Python","JavaScript","Java", "JAVA", "PythoN"}

#print(skill)

#set will print unique values only

required = {"Python", "PythoN"}

common = skill & required

#print(common)

frozenskill = frozenset(skill)
frozendict = frozenset(required) # This will raise an error because frozenset is immutable
#print(frozenskill,frozendict)

team_a = frozenset(["Alice", "Bob", "Charlie"])
team_b = frozenset(["Charlie", "David", "Eve"])

# Union (all unique members from both teams)
all_members = team_a | team_b
print("Union:", all_members)
# Output: frozenset({'Alice', 'Bob', 'Charlie', 'David', 'Eve'})

# Intersection (members on BOTH teams)
shared_members = team_a & team_b
print("Intersection:", shared_members)
# Output: frozenset({'Charlie'})

# Difference (members in Team A, but NOT Team B)
only_a = team_a - team_b
print("Difference:", only_a)
# Output: frozenset({'Alice', 'Bob'})


# Symmetric Difference (members in either team, but NOT both)
unique_to_one_team = team_a ^ team_b
print("Symmetric Diff:", unique_to_one_team)
# Output: frozenset({'Alice', 'Bob', 'David', 'Eve'})

print("printing the forzenset loop values below")

def get_missing_skills(required_skills, candidate_skills):
    # Returns a new frozenset of skills the candidate lacks
    return required_skills - candidate_skills

job_reqs = frozenset(["Python", "SQL", "Git", "Docker"])
applicant = frozenset(["Python", "Git"])

missing = get_missing_skills(job_reqs, applicant)
print("Skills to learn:", missing)
# Output: frozenset({'SQL', 'Docker'})
