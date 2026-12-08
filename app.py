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

# Custom CSS untuk Tampilan Modern & Kartu Tim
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
        font-size: 19px;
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

# Sidebar Navigation (4 Required Menus)
st.sidebar.title("📌 Navigation Menu")
menu = st.sidebar.radio(
    "Select Menu:",
    [
        "Menu 1 — Team",
        "Menu 2 — Graph Visualization",
        "Menu 3 — Java Island Shortest Path",
        "Menu 4 — GNN Visualization"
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
        <p style="font-size: 16px; opacity: 0.9;">Group Name: <strong>Group 1 — Discrete Math</strong></p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<h2 style='text-align: center; font-weight: 800; margin-bottom: 24px;'>TEAM MEMBER PROFILES</h2>", unsafe_allow_html=True)

    # Silakan ubah Nama Lengkap, NIM, nama file foto, Role, dan Kontribusi sesuai kelompok kalian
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
                "Developed Menu 3 (Java Island Shortest Path with Dijkstra)",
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
                "Built Menu 4 (Graph Neural Network Message Passing demo)",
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
# MENU 2 — GRAPH VISUALIZATION
# ==============================================================================
elif menu == "Menu 2 — Graph Visualization":
    st.title("🕸️ Menu 2 — Graph Visualization & Matrix Representation")
    st.write("Define vertices and edges, explore graph matrices, and find the shortest path using **Dijkstra's Algorithm**.")

    col_cfg, col_vis = st.columns([1, 1.35], gap="large")

    with col_cfg:
        st.subheader("⚙️ Graph Configuration")
        graph_type = st.radio("Graph Direction:", ["Undirected", "Directed"], horizontal=True)
        is_weighted = st.checkbox("Use Edge Weights (Nonnegative)", value=True)

        vertices_input = st.text_input("Vertices (comma-separated):", value="A, B, C, D, E")
        default_edges = "A-B-4\nA-C-2\nB-C-1\nB-D-5\nC-D-8\nC-E-10\nD-E-2" if is_weighted else "A-B\nA-C\nB-C\nB-D\nC-E\nD-E"
        edges_input = st.text_area(
            "Edges (one per line: `U-V-Weight` if weighted, or `U-V` if unweighted):",
            value=default_edges,
            height=160
        )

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
    total_dist = None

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

            # Gambar semua edges
            nx.draw_networkx_edges(
                G, pos, ax=ax,
                edge_color="#94a3b8",
                width=2,
                arrows=(graph_type == "Directed"),
                arrowsize=20
            )

            # Sorot edges pada shortest path jika ada
            if shortest_edges:
                nx.draw_networkx_edges(
                    G, pos, ax=ax,
                    edgelist=shortest_edges,
                    edge_color="#ef4444",
                    width=3.8,
                    arrows=(graph_type == "Directed"),
                    arrowsize=22
                )

            # Label bobot edge jika weighted
            if is_weighted:
                edge_labels = nx.get_edge_attributes(G, "weight")
                nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, ax=ax, font_size=11, font_weight="bold")

            ax.set_title(f"{graph_type} ({'Weighted' if is_weighted else 'Unweighted'})", fontsize=13, fontweight="bold")
            ax.axis("off")
            st.pyplot(fig)

    # Bagian Matriks (Adjacency, Degree, Incidence, Laplacian)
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
# MENU 3 — SHORTEST DISTANCE BETWEEN TWO CITIES IN JAVA ISLAND
# ==============================================================================
elif menu == "Menu 3 — Java Island Shortest Path":
    st.title("🗺️ Menu 3 — Shortest Distance Between Two Cities in Java Island")
    st.write("Select a departure city and destination city in Java Island to compute the optimal route and distance (km) using **Dijkstra's Algorithm**.")

    # Koordinat (Longitude, Latitude) untuk tata letak peta Pulau Jawa yang realistis
    city_coords = {
        "Serang": (106.15, -6.12),
        "Jakarta": (106.85, -6.20),
        "Bogor": (106.80, -6.60),
        "Cirebon": (108.55, -6.73),
        "Bandung": (107.61, -6.91),
        "Tegal": (109.13, -6.87),
        "Purwokerto": (109.24, -7.42),
        "Semarang": (110.42, -6.97),
        "Yogyakarta": (110.37, -7.79),
        "Surakarta": (110.82, -7.57),
        "Madiun": (111.52, -7.63),
        "Kediri": (112.01, -7.82),
        "Surabaya": (112.75, -7.25),
        "Malang": (112.63, -7.98),
        "Probolinggo": (113.21, -7.75),
        "Banyuwangi": (114.37, -8.21)
    }

    # Koneksi jalan antar kota & estimasi jarak (km)
    java_roads = [
        ("Serang", "Jakarta", 88),
        ("Jakarta", "Bogor", 56),
        ("Jakarta", "Cirebon", 218),
        ("Bogor", "Bandung", 122),
        ("Bandung", "Cirebon", 130),
        ("Bandung", "Purwokerto", 215),
        ("Cirebon", "Tegal", 73),
        ("Tegal", "Purwokerto", 104),
        ("Tegal", "Semarang", 162),
        ("Purwokerto", "Yogyakarta", 168),
        ("Semarang", "Yogyakarta", 128),
        ("Semarang", "Surakarta", 105),
        ("Yogyakarta", "Surakarta", 65),
        ("Surakarta", "Madiun", 108),
        ("Semarang", "Surabaya", 350),
        ("Madiun", "Kediri", 75),
        ("Madiun", "Surabaya", 165),
        ("Kediri", "Malang", 105),
        ("Surabaya", "Malang", 92),
        ("Surabaya", "Probolinggo", 100),
        ("Malang", "Probolinggo", 95),
        ("Probolinggo", "Banyuwangi", 195)
    ]

    G_java = nx.Graph()
    for city, coord in city_coords.items():
        G_java.add_node(city, pos=coord)
    for u, v, dist in java_roads:
        G_java.add_edge(u, v, weight=dist)

    cities_sorted = sorted(list(city_coords.keys()))
    c1, c2 = st.columns(2)
    origin_city = c1.selectbox("🚩 Origin City (Kota Asal):", cities_sorted, index=cities_sorted.index("Jakarta"))
    dest_city = c2.selectbox("🏁 Destination City (Kota Tujuan):", cities_sorted, index=cities_sorted.index("Surabaya"))

    path_cities = nx.dijkstra_path(G_java, origin_city, dest_city, weight="weight")
    total_km = nx.dijkstra_path_length(G_java, origin_city, dest_city, weight="weight")
    path_edges = list(zip(path_cities, path_cities[1:]))

    # Tampilkan Hasil Rute & Jarak
    res_c1, res_c2 = st.columns([1.6, 1])
    res_c1.success(f"**Shortest Route:** {' ➔ '.join(path_cities)}")
    res_c2.metric("Total Shortest Distance", f"{total_km} km")

    # Rincian segmen perjalanan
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

        # Gambar semua jalan & kota
        nx.draw_networkx_edges(G_java, pos, ax=ax, edge_color="#cbd5e1", width=2)
        node_colors = [
            "#16a34a" if n == origin_city else ("#ef4444" if n == dest_city else ("#f97316" if n in path_cities else "#1e3a8a"))
            for n in G_java.nodes()
        ]
        nx.draw_networkx_nodes(G_java, pos, ax=ax, node_color=node_colors, node_size=450)

        # Sorot rute terpendek
        nx.draw_networkx_edges(G_java, pos, ax=ax, edgelist=path_edges, edge_color="#ef4444", width=4)

        # Label nama kota sedikit di atas titik
        label_pos = {k: (v[0], v[1] + 0.11) for k, v in pos.items()}
        nx.draw_networkx_labels(G_java, label_pos, ax=ax, font_size=8.5, font_weight="bold")

        # Label jarak km di setiap ruas jalan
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

# ==============================================================================
# MENU 4 — GRAPH NEURAL NETWORK (GNN) VISUALIZATION
# ==============================================================================
else:
    st.title("🧠 Menu 4 — Graph Neural Network (GNN) Visualization")
    st.write(
        "An interactive demonstration of **Message Passing** and **Neighborhood Aggregation** in a Graph Neural Network."
    )

    col_ctrl, col_gnn = st.columns([1, 1.35], gap="large")

    with col_ctrl:
        st.subheader("⚙️ GNN Parameters")
        num_features = st.slider("Number of Node Features (Dimension):", min_value=1, max_value=3, value=2)

        nodes_gnn = ["Node 0", "Node 1", "Node 2", "Node 3", "Node 4"]
        edges_gnn = [
            ("Node 0", "Node 1"),
            ("Node 0", "Node 2"),
            ("Node 1", "Node 2"),
            ("Node 1", "Node 3"),
            ("Node 2", "Node 4"),
            ("Node 3", "Node 4")
        ]

        G_gnn = nx.Graph()
        G_gnn.add_nodes_from(nodes_gnn)
        G_gnn.add_edges_from(edges_gnn)

        target_node = st.selectbox("Select Target Node to Inspect & Edit:", nodes_gnn, index=1)

        # Fitur awal default untuk setiap node
        base_features = {
            "Node 0": [1.0, 0.0, 0.5],
            "Node 1": [0.2, 0.8, 0.4],
            "Node 2": [0.6, 0.4, 0.9],
            "Node 3": [0.0, 1.0, 0.2],
            "Node 4": [0.8, 0.2, 0.7]
        }

        st.write(f"**Edit Initial Features for {target_node}:**")
        edited_vals = []
        f_cols = st.columns(num_features)
        for f_idx in range(num_features):
            val = f_cols[f_idx].number_input(
                f"f{f_idx+1}",
                value=float(base_features[target_node][f_idx]),
                step=0.1,
                key=f"gnn_feat_{target_node}_{f_idx}"
            )
            edited_vals.append(val)

    # Susun matriks fitur Layer 0 (H^(0))
    H0 = {}
    for n in nodes_gnn:
        if n == target_node:
            H0[n] = np.array(edited_vals, dtype=float)
        else:
            H0[n]
