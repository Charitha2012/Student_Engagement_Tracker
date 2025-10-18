import networkx as nx
from typing import Dict, List
from itertools import combinations

def build_graph(student_mappings: Dict[str, List[str]]) -> Dict:
    """
    Builds a bipartite graph of students and clubs to show their connections
    and identifies engagement gaps between students.
    """
    B = nx.Graph()
    students = list(student_mappings.keys())
    
    # Get a unique set of all clubs
    all_clubs = set()
    for clubs in student_mappings.values():
        all_clubs.update(clubs)
    
    # Add nodes to the graph with a 'type' attribute
    B.add_nodes_from(students, type='student')
    B.add_nodes_from(all_clubs, type='club')

    # Create edges from each student to their clubs
    for student, clubs in student_mappings.items():
        for club in clubs:
            B.add_edge(student, club)

    # Prepare nodes for D3, adding type information for visualization
    nodes_d3 = []
    for node, data in B.nodes(data=True):
        node_info = {"id": node, "type": data['type']}
        if data['type'] == 'student':
            node_info["clubs"] = student_mappings.get(node, [])
        nodes_d3.append(node_info)

    # Prepare edges for D3 (student-to-club connections)
    edges_d3 = [{"source": u, "target": v} for u, v in B.edges()]

    # Identify "missing links" between students
    # A missing link exists if two students don't share a club (path length > 2)
    # but are connected via a mutual student (path length == 4).
    missing_links_d3 = []
    for u, v in combinations(students, 2):
        # Check if a path exists and is not a direct club connection
        if nx.has_path(B, u, v) and nx.shortest_path_length(B, u, v) > 2:
            path_len = nx.shortest_path_length(B, u, v)
            if path_len == 4:
                # Find mutual student connectors
                # Get friends of u (students in the same clubs as u)
                friends_of_u = set()
                for club in B.neighbors(u):
                    friends_of_u.update(B.neighbors(club))
                friends_of_u.remove(u) # Remove self from set

                # Get friends of v
                friends_of_v = set()
                for club in B.neighbors(v):
                    friends_of_v.update(B.neighbors(club))
                friends_of_v.remove(v)

                # The intersection is the set of mutual student connections
                mutual_connectors = list(friends_of_u.intersection(friends_of_v))
                
                if mutual_connectors:
                    missing_links_d3.append({
                        "source": u,
                        "target": v,
                        "mutual_connectors": mutual_connectors
                    })

    return {
        "nodes": nodes_d3,
        "edges": edges_d3,
        "missing_links": missing_links_d3
    }

