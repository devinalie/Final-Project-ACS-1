import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

st.set_page_config(
    page_title="Discrete Mathematics - Final Project",
    page_icon="🕸️",
    layout="wide"
)

# Custom CSS for Modern UI & Team Member Cards
st.markdown("""
<style>
    .hero-box {
        background: linear-gradient(135deg, #0f172a, #1e3a8a);
        color: white;
        padding: 32px 24px;
        border-radius: 18px;
        text-align: center;
        margin-bottom: 24px;
        box-shadow: 0 10px 25px rgba(15, 23, 42, 0.15);
    }
    .team-card {
        background: linear-gradient(145deg, #ffffff, #f8fafc);
        border: 1px solid #e2e8f0;
        border-radius: 18px;
        padding: 20px 16px;
        text-align: center;
        box-shadow: 0 8px 20px rgba(15, 23, 42, 0.06);
        margin-top: 12px;
        color: #1e293b;
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }
    .team-card:hover {
        transform: translateY(-4px);
        box-shadow: 0 12px 24px rgba(15, 23, 42, 0.12);
    }
    .member-name {
        font-size: 18px;
        font-weight: 800;
        color: #0f172a;
        margin-bottom: 4px;
    }
    .member-nim {
        font-size: 14px;
        font-weight: 600;
        color: #64748b;
        margin-bottom: 12px;
    }
    .role-badge {
        display: inline-block;
        background: linear-gradient(90deg, #f97316, #ea580c);
        color: white;
        font-size: 13px;
        font-weight: 700;
        padding: 8px 14px;
        border-radius: 12px;
        margin-bottom: 14px;
        line-height: 1.4;
    }
    .contrib-box {
        text-align: left;
        background-color: #f1f5f9;
        padding: 12px 14px;
        border-radius: 12px;
        font-size: 13.5px;
        color: #334155;
    }
</style>
""", unsafe_allow_html=True)

# ==============================================================================
# SHARED GRAPH STATE ACROSS MENUS (Menu 2 <-> Menu 4)
# ==============================================================================
if "shared_vertices" not in st.session_state:
    st.session_state.shared_vertices = "A, B, C, D, E"
if "shared_edges_weighted" not in st.session_state:
    st.session_state.shared_edges_weighted = "A-B-4\nA-C-2\nB-C-1\nB-D-5\nC-D-8\nC-E-10\nD-E-2"
if "shared_edges_unweighted" not in st.session_state:
    st.session_state.shared_edges_unweighted = "A-B\nA-C\nB-C\nB-D\nC-E\nD-E"
if "shared_directed" not in st.session_state:
    st.session_state.shared_directed = "Undirected"
if "shared_weighted" not in st.session_state:
    st.session_state.shared_weighted = True

# Sidebar Navigation (4 Required Menus)
st.sidebar.title("📌 Navigation Menu")
menu = st.sidebar.radio(
    "Select Menu:",
    [
        "Team",
        "Graph Visualization",
        "Java Island Shortest Path",
        "GNN Visualization"
    ]
)

# ==============================================================================
# MENU 1 — TEAM
# ==============================================================================
if menu == "Menu 1 — Team":
    st.markdown("""
    <div class="hero-box">
        <h1 style="margin-bottom: 8px;">🕸️ GRAPH & GNN INTERACTIVE EXPLORER</h1>
        <p style="font-size: 18px; margin-bottom: 4px;"><strong>Discrete Mathematics Final Project</strong></p>
        <p style="font-size: 16px; opacity: 0.9;">Group Name: <strong>Group 1 — Discrete Innovators</strong></p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<h2 style='text-align: center; font-weight: 800; margin-bottom: 24px;'>TEAM MEMBER PROFILES</h2>", unsafe_allow_html=True)

    # Make sure photo1.jpg, photo2.jpg, and photo3.jpg match your uploaded filenames in GitHub
    team = [
        {
            "name": "DEVINA LIE",
            "nim": "Student ID: 021202600003",
            "photo": "IMG-20261208-WA0009.jpg",
            "role": "🚀 DevOps & Project Manager / Team Leader",
            "contributions": [
                "Led the team and coordinated project milestones",
                "Managed GitHub repository & Streamlit Cloud deployment",
                "Designed Menu 1 (Team Profile) and overall UI layout"
            ]
        },
        {
            "name": "IDA AYU ANNASTASHYA PUTRI",
            "nim": "Student ID: 021202600014",
            "photo": "IMG-20261208-WA0008.jpg",
            "role": "🧪 Quality Assurance (QA) & Algorithm Analyst",
            "contributions": [
                "Developed Menu 3 (Customizable Java Island Shortest Path)",
                "Verified graph matrices (Adjacency, Degree, Incidence, Laplacian)",
                "Conducted test cases and compiled project documentation"
            ]
        },
        {
            "name": "TESSA AFIKA ANANTASYA",
            "nim": "Student ID: 021202600033",
            "photo": "IMG-20261208-WA0011.jpg",
            "role": "💻 Back-End & Graph Visualization Developer",
            "contributions": [
                "Implemented Menu 2 (Interactive Graph & Dijkstra Visualizer)",
                "Built Menu 4 (Connected GNN Message Passing demo)",
                "Handled NetworkX, NumPy, and Matplotlib rendering"
            ]
        }
    ]

    cols = st.columns(3, gap="large")
    for idx, member in enumerate(team):
        with cols[idx]:
            st.image(member["photo"], use_container_width=True)
            contrib_html = "".join([f"<li>{item}</li>" for item in member["contributions"]])
            st.markdown(f"""
            <div class="team-card">
                <div class="member-name">{member['name']}</div>
                <div class="member-nim">{member['nim']}</div>
                <div class="role-badge">{member['role']}</div>
                <div class="contrib-box">
                    <strong>Contributions to the Project:</strong>
                    <ul style="margin-top: 6px; padding-left: 18px; margin-bottom: 0;">
                        {contrib_html}
                    </ul>
                </div>
            </div>
            """, unsafe_allow_html=True)

# ==============================================================================
# MENU 2 — GRAPH VISUALIZATION (SYNCED WITH MENU 4)
# ==============================================================================
elif menu == "Menu 2 — Graph Visualization":
    st.title("🕸️ Menu 2 — Graph Visualization & Matrix Representation")
    st.info("🔗 **Connected Graph:** Any vertices and edges you configure here are automatically synchronized with **Menu 4 (GNN Visualization)**!")

    col_cfg, col_vis = st.columns([1, 1.35], gap="large")

    with col_cfg:
        st.subheader("⚙️ Graph Configuration")
        graph_type = st.radio(
            "Graph Direction:",
            ["Undirected", "Directed"],
            index=0 if st.session_state.shared_directed == "Undirected" else 1,
            horizontal=True
        )
        st.session_state.shared_directed = graph_type

        is_weighted = st.checkbox("Use Edge Weights (Nonnegative)", value=st.session_state.shared_weighted)
        st.session_state.shared_weighted = is_weighted

        vertices_input = st.text_input("Vertices (comma-separated):", value=st.session_state.shared_vertices)
        st.session_state.shared_vertices = vertices_input

        current_edges_default = st.session_state.shared_edges_weighted if is_weighted else st.session_state.shared_edges_unweighted
        edges_input = st.text_area(
            "Edges (one per line: `U-V-Weight` if weighted, or `U-V` if unweighted):",
            value=current_edges_default,
            height=160
        )
        if is_weighted:
            st.session_state.shared_edges_weighted = edges_input
        else:
            st.session_state.shared_edges_unweighted = edges_input

    vertices = [v.strip() for v in vertices_input.split(",") if v.strip()]
    G = nx.DiGraph() if graph_type == "Directed" else nx.Graph()
    G.add_nodes_from(vertices)

    invalid_lines = []
    negative_weight = False
    for line in edges_input.splitlines():
        line = line.strip()
        if not line:
            continue
        parts = [p.strip() for p in line.split("-")]
        if is_weighted:
            if len(parts) == 3 and parts[0] and parts[1]:
                try:
                    w = float(parts[2])
                    if w < 0:
                        negative_weight = True
                    else:
                        w_clean = int(w) if w.is_integer() else w
                        G.add_edge(parts[0], parts[1], weight=w_clean)
                except ValueError:
                    invalid_lines.append(line)
            elif len(parts) == 2 and parts[0] and parts[1]:
                G.add_edge(parts[0], parts[1], weight=1)
            else:
                invalid_lines.append(line)
        else:
            if len(parts) >= 2 and parts[0] and parts[1]:
                G.add_edge(parts[0], parts[1])
            else:
                invalid_lines.append(line)

    if negative_weight:
        st.error("Dijkstra's algorithm requires nonnegative edge weights (>= 0). Negative edges were ignored.")
    if invalid_lines:
        st.warning(f"Ignored invalid edge format: {', '.join(invalid_lines)}")

    node_list = list(G.nodes())
    shortest_path = []
    shortest_edges = []

    with col_cfg:
        st.divider()
        st.subheader("🧭 Shortest Path (Dijkstra's Algorithm)")
        if len(node_list) >= 2:
            c_src, c_dst = st.columns(2)
            src_node = c_src.selectbox("Source Vertex:", node_list, index=0)
            dst_node = c_dst.selectbox("Destination Vertex:", node_list, index=len(node_list) - 1)
            run_dijkstra = st.checkbox("Highlight Shortest Path", value=True)

            if run_dijkstra:
                try:
                    weight_param = "weight" if is_weighted else None
                    shortest_path = nx.dijkstra_path(G, src_node, dst_node, weight=weight_param)
                    total_dist = nx.dijkstra_path_length(G, src_node, dst_node, weight=weight_param)
                    shortest_edges = list(zip(shortest_path, shortest_path[1:]))
                    st.success(f"**Path:** {' → '.join(shortest_path)}\n\n**Total Distance:** {total_dist}")
                except nx.NetworkXNoPath:
                    st.error(f"No path exists from **{src_node}** to **{dst_node}**.")
        else:
            st.info("Add at least 2 vertices to run Dijkstra's algorithm.")

    with col_vis:
        st.subheader("🎨 Interactive Graph Display")
        if len(node_list) == 0:
            st.error("Please enter at least one vertex.")
        else:
            fig, ax = plt.subplots(figsize=(7.5, 5.5))
            pos = nx.spring_layout(G, seed=42)

            node_colors = ["#ef4444" if n in shortest_path else "#2563eb" for n in G.nodes()]
            nx.draw_networkx_nodes(G, pos, ax=ax, node_color=node_colors, node_size=1300)
            nx.draw_networkx_labels(G, pos, ax=ax, font_color="white", font_weight="bold", font_size=12)

            nx.draw_networkx_edges(
                G, pos, ax=ax,
                edge_color="#94a3b8",
                width=2,
                arrows=(graph_type == "Directed"),
                arrowsize=20
            )

            if shortest_edges:
                nx.draw_networkx_edges(
                    G, pos, ax=ax,
                    edgelist=shortest_edges,
                    edge_color="#ef4444",
                    width=3.8,
                    arrows=(graph_type == "Directed"),
                    arrowsize=22
                )

            if is_weighted:
                edge_labels = nx.get_edge_attributes(G, "weight")
                nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, ax=ax, font_size=11, font_weight="bold")

            ax.set_title(f"{graph_type} ({'Weighted' if is_weighted else 'Unweighted'})", fontsize=13, fontweight="bold")
            ax.axis("off")
            st.pyplot(fig)

    if len(node_list) > 0:
        st.divider()
        st.subheader("📊 Graph Matrices")
        if graph_type == "Undirected" and not is_weighted:
            st.caption("Showing Adjacency, Degree, Incidence, and Laplacian matrices for the **undirected, unweighted** graph.")
            adj_mat = nx.to_numpy_array(G, nodelist=node_list, dtype=int)
            deg_mat = np.diag([G.degree(n) for n in node_list])
            inc_mat = nx.incidence_matrix(G, nodelist=node_list, oriented=False).toarray().astype(int)
            lap_mat = deg_mat - adj_mat

            edge_names = [f"e{i+1}({u}-{v})" for i, (u, v) in enumerate(G.edges())]

            m_col1, m_col2 = st.columns(2)
            with m_col1:
                st.write("**1. Adjacency Matrix ($A$)**")
                st.dataframe(pd.DataFrame(adj_mat, index=node_list, columns=node_list), use_container_width=True)
                st.write("**3. Incidence Matrix ($M$)**")
                if len(edge_names) > 0:
                    st.dataframe(pd.DataFrame(inc_mat, index=node_list, columns=edge_names), use_container_width=True)
                else:
                    st.info("No edges available for Incidence Matrix.")

            with m_col2:
                st.write("**2. Degree Matrix ($D$)**")
                st.dataframe(pd.DataFrame(deg_mat, index=node_list, columns=node_list), use_container_width=True)
                st.write("**4. Laplacian Matrix ($L = D - A$)**")
                st.dataframe(pd.DataFrame(lap_mat, index=node_list, columns=node_list), use_container_width=True)
        else:
            st.info("ℹ️ Switch to **Undirected** and uncheck **Use Edge Weights** above to display all 4 matrices (Adjacency, Degree, Incidence, and Laplacian Matrix). Below is the current Adjacency Matrix:")
            adj_mat = nx.to_numpy_array(G, nodelist=node_list, weight="weight" if is_weighted else None)
            st.dataframe(pd.DataFrame(adj_mat, index=node_list, columns=node_list), use_container_width=True)

# ==============================================================================
# MENU 3 — SHORTEST DISTANCE BETWEEN TWO CITIES IN JAVA ISLAND (CUSTOMIZABLE)
# ==============================================================================
elif menu == "Menu 3 — Java Island Shortest Path":
    st.title("🗺️ Menu 3 — Shortest Distance Between Two Cities in Java Island")
    st.write("Customize cities and road connections across Java Island, then compute the shortest path from origin to destination using **Dijkstra's Algorithm**.")

    default_cities_text = (
        "Serang, 106.15, -6.12\n"
        "Jakarta, 106.85, -6.20\n"
        "Bogor, 106.80, -6.60\n"
        "Cikarang, 107.15, -6.26\n"
        "Karawang, 107.30, -6.30\n"
        "Bandung, 107.61, -6.91\n"
        "Cirebon, 108.55, -6.73\n"
        "Tegal, 109.13, -6.87\n"
        "Purwokerto, 109.24, -7.42\n"
        "Semarang, 110.42, -6.97\n"
        "Yogyakarta, 110.37, -7.79\n"
        "Surakarta, 110.82, -7.57\n"
        "Madiun, 111.52, -7.63\n"
        "Kediri, 112.01, -7.82\n"
        "Surabaya, 112.75, -7.25\n"
        "Malang, 112.63, -7.98\n"
        "Probolinggo, 113.21, -7.75\n"
        "Banyuwangi, 114.37, -8.21"
    )

    default_roads_text = (
        "Serang - Jakarta - 88\n"
        "Jakarta - Bogor - 56\n"
        "Jakarta - Cikarang - 38\n"
        "Cikarang - Karawang - 25\n"
        "Karawang - Bandung - 95\n"
        "Karawang - Cirebon - 160\n"
        "Bogor - Bandung - 122\n"
        "Bandung - Cirebon - 130\n"
        "Bandung - Purwokerto - 215\n"
        "Cirebon - Tegal - 73\n"
        "Tegal - Purwokerto - 104\n"
        "Tegal - Semarang - 162\n"
        "Purwokerto - Yogyakarta - 168\n"
        "Semarang - Yogyakarta - 128\n"
        "Semarang - Surakarta - 105\n"
        "Yogyakarta - Surakarta - 65\n"
        "Surakarta - Madiun - 108\n"
        "Semarang - Surabaya - 350\n"
        "Madiun - Kediri - 75\n"
        "Madiun - Surabaya - 165\n"
        "Kediri - Malang - 105\n"
        "Surabaya - Malang - 92\n"
        "Surabaya - Probolinggo - 100\n"
        "Malang - Probolinggo - 95\n"
        "Probolinggo - Banyuwangi - 195"
    )

    with st.expander("🛠️ Customize Java Island Cities & Road Network (Add / Edit / Remove)", expanded=False):
        st.caption("Edit the lists below to add new cities in Java, adjust coordinates, or modify road distances (km).")
        cust_c1, cust_c2 = st.columns(2)
        with cust_c1:
            cities_raw = st.text_area(
                "Cities (`City Name, Longitude, Latitude`):",
                value=default_cities_text,
                height=220
            )
        with cust_c2:
            roads_raw = st.text_area(
                "Road Connections (`City A - City B - Distance_km`):",
                value=default_roads_text,
                height=220
            )

    city_coords = {}
    for line in cities_raw.splitlines():
        parts = [p.strip() for p in line.split(",")]
        if len(parts) >= 3 and parts[0]:
            try:
                lon = float(parts[1])
                lat = float(parts[2])
                city_coords[parts[0]] = (lon, lat)
            except ValueError:
                pass
        elif len(parts) == 1 and parts[0]:
            city_coords[parts[0]] = (110.0 + len(city_coords) * 0.2, -7.2)

    G_java = nx.Graph()
    for city, coord in city_coords.items():
        G_java.add_node(city, pos=coord)

    for line in roads_raw.splitlines():
        parts = [p.strip() for p in line.split("-")]
        if len(parts) == 3 and parts[0] and parts[1]:
            try:
                dist = float(parts[2])
                if dist >= 0:
                    dist_clean = int(dist) if dist.is_integer() else dist
                    if parts[0] not in G_java:
                        G_java.add_node(parts[0], pos=(110.0, -7.0))
                    if parts[1] not in G_java:
                        G_java.add_node(parts[1], pos=(110.5, -7.0))
                    G_java.add_edge(parts[0], parts[1], weight=dist_clean)
            except ValueError:
                pass

    cities_sorted = sorted(list(G_java.nodes()))
    if len(cities_sorted) < 2:
        st.error("Please define at least 2 cities in the network.")
    else:
        default_orig_idx = cities_sorted.index("Jakarta") if "Jakarta" in cities_sorted else 0
        default_dest_idx = cities_sorted.index("Surabaya") if "Surabaya" in cities_sorted else len(cities_sorted) - 1

        c1, c2 = st.columns(2)
        origin_city = c1.selectbox("🚩 Origin City (Start):", cities_sorted, index=default_orig_idx)
        dest_city = c2.selectbox("🏁 Destination City (End):", cities_sorted, index=default_dest_idx)

        try:
            path_cities = nx.dijkstra_path(G_java, origin_city, dest_city, weight="weight")
            total_km = nx.dijkstra_path_length(G_java, origin_city, dest_city, weight="weight")
            path_edges = list(zip(path_cities, path_cities[1:]))

            res_c1, res_c2 = st.columns([1.6, 1])
            res_c1.success(f"**Shortest Route:** {' ➔ '.join(path_cities)}")
            res_c2.metric("Total Shortest Distance", f"{total_km} km")

            segment_rows = []
            cum_dist = 0
            for u, v in path_edges:
                d = G_java[u][v]["weight"]
                cum_dist += d
                segment_rows.append({"From": u, "To": v, "Segment Distance (km)": d, "Cumulative (km)": cum_dist})

            col_map, col_seg = st.columns([1.5, 1], gap="large")
            with col_map:
                fig, ax = plt.subplots(figsize=(10, 4.8))
                pos = nx.get_node_attributes(G_java, "pos")

                nx.draw_networkx_edges(G_java, pos, ax=ax, edge_color="#cbd5e1", width=2)
                node_colors = [
                    "#16a34a" if n == origin_city else ("#ef4444" if n == dest_city else ("#f97316" if n in path_cities else "#1e3a8a"))
                    for n in G_java.nodes()
                ]
                nx.draw_networkx_nodes(G_java, pos, ax=ax, node_color=node_colors, node_size=450)
                nx.draw_networkx_edges(G_java, pos, ax=ax, edgelist=path_edges, edge_color="#ef4444", width=4)

                label_pos = {k: (v[0], v[1] + 0.11) for k, v in pos.items()}
                nx.draw_networkx_labels(G_java, label_pos, ax=ax, font_size=8.5, font_weight="bold")

                edge_labels = nx.get_edge_attributes(G_java, "weight")
                nx.draw_networkx_edge_labels(G_java, pos, edge_labels=edge_labels, ax=ax, font_size=7.5)

                ax.set_title("Java Island Road Network & Dijkstra Shortest Path (km)", fontsize=12, fontweight="bold")
                ax.set_xlabel("Longitude (°E)")
                ax.set_ylabel("Latitude (°S)")
                ax.grid(True, linestyle="--", alpha=0.3)
                st.pyplot(fig)

            with col_seg:
                st.subheader("📋 Route Breakdown")
                if segment_rows:
                    st.dataframe(pd.DataFrame(segment_rows), use_container_width=True, hide_index=True)
                else:
                    st.info("Origin and destination cities are the same (0 km).")
        except nx.NetworkXNoPath:
            st.error(f"No road path connects **{origin_city}** to **{dest_city}**. Add a connecting road in the customizer above.")

# ==============================================================================
# MENU 4 — GRAPH NEURAL NETWORK (GNN) VISUALIZATION (SYNCED WITH MENU 2)
# ==============================================================================
else:
    st.title("🧠 Menu 4 — Graph Neural Network (GNN) Visualization")
    st.write(
        "An interactive demonstration of **Message Passing** and **Neighborhood Aggregation** in a Graph Neural Network."
    )

    col_ctrl, col_gnn = st.columns([1, 1.35], gap="large")

    with col_ctrl:
        st.subheader("⚙️ GNN Parameters & Graph Source")
        graph_source = st.radio(
            "Graph Topology Source:",
            ["Use Graph from Menu 2 (Connected)", "Use Default Sample Graph"],
            index=0
        )

        G_gnn = nx.Graph()
        if graph_source == "Use Graph from Menu 2 (Connected)":
            v_list = [v.strip() for v in st.session_state.shared_vertices.split(",") if v.strip()]
            e_text = st.session_state.shared_edges_weighted if st.session_state.shared_weighted else st.session_state.shared_edges_unweighted
            G_gnn.add_nodes_from(v_list)
            for line in e_text.splitlines():
                parts = [p.strip() for p in line.split("-")]
                if len(parts) >= 2 and parts[0] and parts[1]:
                    G_gnn.add_edge(parts[0], parts[1])
            if len(G_gnn.nodes()) == 0:
                G_gnn.add_nodes_from(["A", "B", "C"])
                G_gnn.add_edges_from([("A", "B"), ("B", "C")])
        else:
            G_gnn.add_nodes_from(["Node 0", "Node 1", "Node 2", "Node 3", "Node 4"])
            G_gnn.add_edges_from([
                ("Node 0", "Node 1"),
                ("Node 0", "Node 2"),
                ("Node 1", "Node 2"),
                ("Node 1", "Node 3"),
                ("Node 2", "Node 4"),
                ("Node 3", "Node 4")
            ])

        nodes_gnn = list(G_gnn.nodes())
        num_features = st.slider("Number of Node Features (Dimension):", min_value=1, max_value=3, value=2)
        target_node = st.selectbox("Select Target Node to Inspect & Edit:", nodes_gnn, index=0)

        # Generate deterministic initial features safely for ANY node names (prevents KeyError)
        base_features = {}
        for idx, node_name in enumerate(nodes_gnn):
            rng = np.random.default_rng(seed=100 + idx)
            base_features[node_name] = np.round(rng.uniform(0.1, 1.0, size=3), 2).tolist()

        st.write(f"**Edit Initial Features for {target_node}:**")
        edited_vals = []
        f_cols = st.columns(num_features)
        for f_idx in range(num_features):
            val = f_cols[f_idx].number_input(
                f"f{f_idx+1}",
                value=float(base_features[target_node][f_idx]),
                step=0.1,
                key=f"gnn_feat_{graph_source}_{target_node}_{f_idx}"
            )
            edited_vals.append(val)

    # Build Layer 0 feature matrix H^(0) safely using .get()
    H0 = {}
    for n in nodes_gnn:
        if n == target_node:
            H0[n] = np.array(edited_vals, dtype=float)
        else:
            default_vec = base_features.get(n, [0.5, 0.5, 0.5])
            H0[n] = np.array(default_vec[:num_features], dtype=float)

    def gnn_layer_step(H_prev, graph):
        H_next = {}
        for node in graph.nodes():
            neighbors = list(graph.neighbors(node))
            group_vectors = [H_prev[node]] + [H_prev[nbr] for nbr in neighbors]
            H_next[node] = np.round(np.mean(group_vectors, axis=0), 3)
        return H_next

    H1 = gnn_layer_step(H0, G_gnn)
    H2 = gnn_layer_step(H1, G_gnn)

    neighbors_of_target = list(G_gnn.neighbors(target_node))

    with col_gnn:
        st.subheader("🎨 Message Passing Graph")
        fig, ax = plt.subplots(figsize=(7.5, 4.8))
        pos = nx.spring_layout(G_gnn, seed=42)

        node_colors = [
            "#ef4444" if n == target_node else ("#f59e0b" if n in neighbors_of_target else "#3b82f6")
            for n in G_gnn.nodes()
        ]
        nx.draw_networkx_nodes(G_gnn, pos, ax=ax, node_color=node_colors, node_size=1400)
        nx.draw_networkx_labels(G_gnn, pos, ax=ax, font_color="white", font_weight="bold", font_size=10)

        incoming_edges = [(nbr, target_node) for nbr in neighbors_of_target]
        nx.draw_networkx_edges(G_gnn, pos, ax=ax, edge_color="#cbd5e1", width=2)
        nx.draw_networkx_edges(G_gnn, pos, ax=ax, edgelist=incoming_edges, edge_color="#f59e0b", width=3.5)

        feat_labels = {n: f"\n\nH¹={list(H1[n])}" for n in G_gnn.nodes()}
        nx.draw_networkx_labels(G_gnn, pos, labels=feat_labels, ax=ax, font_size=8.5, font_color="#0f172a")

        nbr_text = ", ".join(neighbors_of_target) if neighbors_of_target else "None"
        ax.set_title(f"Red: Target ({target_node}) | Orange: 1-Hop Neighbors ({nbr_text})", fontsize=11, fontweight="bold")
        ax.axis("off")
        st.pyplot(fig)

    st.divider()
    st.subheader("📈 Node Feature Evolution Across GNN Layers")

    table_rows = []
    for n in nodes_gnn:
        nbr_list = list(G_gnn.neighbors(n))
        table_rows.append({
            "Node": f"{n} (Target)" if n == target_node else (f"{n} (Neighbor)" if n in neighbors_of_target else n),
            "Neighbors N(v)": ", ".join(nbr_list) if nbr_list else "None (Isolated)",
            "Initial Features H⁽⁰⁾": str(list(np.round(H0[n], 3))),
            "After Layer 1 H⁽¹⁾": str(list(H1[n])),
            "After Layer 2 H⁽²⁾": str(list(H2[n]))
        })
    st.dataframe(pd.DataFrame(table_rows), use_container_width=True, hide_index=True)

    st.subheader(f"🔍 Step-by-Step Aggregation for {target_node}")
    nbr_display = ", ".join(neighbors_of_target) if neighbors_of_target else "None"
    st.info(
        f"**1-Hop Neighbors of {target_node}:** `{nbr_display}`\n\n"
        f"- **Layer 0 (Initial):** $h_{{{target_node}}}^{{(0)}} = {list(np.round(H0[target_node], 3))}$\n"
        f"- **Layer 1 (Mean of {target_node} & 1-hop neighbors):** $h_{{{target_node}}}^{{(1)}} = {list(H1[target_node])}$\n"
        f"- **Layer 2 (Includes 2-hop neighborhood information):** $h_{{{target_node}}}^{{(2)}} = {list(H2[target_node])}$"
    )

    with st.expander("📖 Aggregation Rule & Assumptions Explanation", expanded=True):
        st.markdown("""
        **1. Neighborhood Mean Aggregation Rule (with Self-Loop):**
        At each GNN layer $l$, every vertex $v$ updates its feature vector $h_v^{(l+1)}$ by taking the element-wise arithmetic mean of its own previous feature vector and the feature vectors of all adjacent vertices $u \\in \\mathcal{N}(v)$:
        $$h_v^{(l+1)} = \\frac{1}{|\\mathcal{N}(v)| + 1} \\left( h_v^{(l)} + \\sum_{u \\in \\mathcal{N}(v)} h_u^{(l)} \\right)$$

        **2. How Neighboring Nodes Influence Representations:**
        - **Layer 1 ($H^{(1)}$):** Directly blends a node's initial features with its immediate (**1-hop**) neighbors. Changing the target node's initial features immediately shifts both its own representation and its neighbors' updated features.
        - **Layer 2 ($H^{(2)}$):** Because neighbors already absorbed information from their own neighbors in Layer 1, applying a second aggregation layer propagates information from **2-hop** neighbors across the graph, smoothing node features across connected regions.

        **3. Simplifying Assumptions:**
        - **Identity Weight Matrix & Linear Activation:** To focus purely on topological message passing, learnable weight matrices $W^{(l)}$ are set to the identity matrix $I$ and nonlinear activation functions (such as ReLU) are omitted.
        - **Undirected & Unweighted Topology:** Information flows symmetrically between connected nodes with equal importance during message passing.
        """)
