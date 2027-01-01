import streamlit as st

# Custom Page Config & Enhanced Color Palette
st.set_page_config(
    page_title="Engage Hempstead",
    page_icon="🏛️",
    layout="wide",
)

st.markdown(
    """
    <style>
    /* Global Page Background */
    .stApp {
        background-color: #f0f4f8;
    }
    
    /* Header & Title Styling */
    h1 {
        color: #0b2545 !important;
        font-family: 'Helvetica Neue', sans-serif;
        font-weight: 700;
        letter-spacing: -0.5px;
    }
    h2, h3 {
        color: #134074 !important;
    }
    
    /* Sidebar Styling */
    section[data-testid="stSidebar"] {
        background-color: #ffffff;
        border-right: 2px solid #d0dbe5;
    }
    
    /* Custom Container / Card Styling */
    div[data-testid="stVerticalBlock"] > div[data-testid="stBlock"] {
        border-radius: 8px;
    }
    
    /* Primary Buttons Styling */
    button[kind="primary"] {
        background-color: #134074 !important;
        border-color: #134074 !important;
        border-radius: 6px !important;
    }
    button[kind="primary"]:hover {
        background-color: #8da9c4 !important;
        border-color: #8da9c4 !important;
        color: #0b2545 !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ==========================================
# EARLY EXIT CHECK (Blank screen if declined)
# ==========================================
if "agreement" in st.session_state and st.session_state.agreement is False:
  st.stop()


@st.dialog(" ")
def pop_up_window():
  st.markdown("# **🏛️ Important Notice**")
  st.write(
      "This website collects real comments from real residents, and is reviewed"
      " by municipal officials. By clicking on 'I Accept' below, you"
      " automatically consent to releasing your comments to them and agree to"
      " make all submissions appropriate and respectful. Thank you."
  )
  st.markdown("---")
  btn1, btn2 = st.columns([1, 1])
  with btn1:
    agree = st.button("I Accept", type="primary", use_container_width=True)
  with btn2:
    disagree = st.button(
        "Decline and Exit", type="primary", use_container_width=True
    )

  if agree:
    st.session_state.agreement = True
    st.rerun()
  if disagree:
    st.session_state.agreement = False
    st.rerun()


def handle_comments():
  if "comment_list" not in st.session_state:
    st.session_state.count = 0
    st.session_state.comment_list = ""
  if "last_action" not in st.session_state:
    st.session_state.last_action = None
  if "last_submission" not in st.session_state:
    st.session_state.last_submission = ""

  # Used Gemini(AI) to revise while loop on previously on line 4 into nested if statement and to create a list and add comments to list
  # Used Gemini(AI) to guide changing dictionary placement, previously lines 3-4
  # Used Gemini(AI) to determined a dicitonary operator to add a key/value pair to the dictionary (line 13)
  # Used Gemini(AI) to fix NameError when code is rerun by streamlit (previously line 7)
  # Used Gemini(AI) to debug the code whenever there was an error (improperly incrementing keys in dicitonary, undo button not working)

  st.markdown("---")

  # Dynamic key for the text input to ensure clean state resets
  input_key = f"input_field_{st.session_state.count}"

  comment = st.text_input(
      "What would you like to say?",
      placeholder="Type your feedback for municipal officials...",
      key=input_key,
  )

  col1, col2 = st.columns([1, 1])
  with col1:
    comment_submission = st.button(
        "Submit commentary",
        type="primary",
        use_container_width=True,
        key=f"sub_{st.session_state.count}",
    )
  with col2:
    reverse = st.button(
        "Undo", use_container_width=True, key=f"undo_{st.session_state.count}"
    )

  if comment_submission:
    if comment.strip():
      if st.session_state.count == 0:
        st.session_state.comment_list = comment
      else:
        current_key = "comment" + str(st.session_state.count)
        st.session_state[current_key] = comment

      st.session_state.last_submission = comment
      st.session_state.last_action = "submitted"

      # INCREMENT COUNT HERE so the next comment goes to the dynamic dictionary! (Gemini debug)
      st.session_state.count += 1
      st.rerun()
    else:
      st.session_state.last_action = "warning"

  if reverse:
    if st.session_state.count > 0:
      if st.session_state.count == 1:
        st.session_state.comment_list = ""
      else:
        prev_key = "comment" + str(st.session_state.count - 1)
        if prev_key in st.session_state:
          st.session_state[prev_key] = ""

      st.session_state.count -= 1
      st.session_state.last_action = "unsent"
      st.rerun()
    else:
      st.session_state.last_action = "nothing_to_undo"

  # Render banners and feedback below controls
  if st.session_state.last_action == "submitted":
    st.success("✅ Your feedback has been submitted! This is your submission:")
    st.text(st.session_state.last_submission)
  elif st.session_state.last_action == "warning":
    st.warning("⚠️ Please type a comment.")
  elif st.session_state.last_action == "unsent":
    st.success("This comment has been unsent.")
  elif st.session_state.last_action == "nothing_to_undo":
    st.info("No submitted comment to undo.")


# Complete Official Village of Hempstead DRI Projects Database stored in Session State (Gemini)
if "dri_projects" not in st.session_state:
  st.session_state.dri_projects = {
      "Main Street & Fulton Avenue Streetscape & Pedestrian Safety": (
          "In Progress"
      ),
      "New Downtown Pedestrian Plaza & Helen Keller Way Pocket Park": (
          "Planning"
      ),
      "Denton Green Park Improvements": "In Progress",
      "Mirschel Park Community Improvements & Recreation": "Planning",
      "Mixed-Use Infill Development (Fulton Ave / Parking Lot Redevelopment)": (
          "Planning"
      ),
      "Workforce Center and Innovation Hub": "In Progress",
      "African American Museum of Nassau County (AAMNC) Expansion": "Planning",
      "Village Public Library First Floor Renovation & Reading Garden": (
          "Complete"
      ),
      "Small-Business Improvement & Facade Grants": "In Progress",
  }

if "logged_in" not in st.session_state or st.session_state.logged_in == False:
  st.session_state.logged_in = False
  sample_login = {
      "resident1": "hempstead123",
      "lawmaker3": "revitalize23",
  }

  col_a, col_b, col_c = st.columns([1, 2, 1])
  with col_b:
    with st.container(border=True):
      st.title("🏛️ Engage Hempstead")
      st.caption("Village Civic Portal & Project Feedback System")
      st.markdown("---")
      st.text(
          "Please enter your login information into the marked fields below."
      )

      with st.form("Login info"):
        username_input = st.text_input("Username:")
        pwd = st.text_input("Password", type="password")
        submitted = st.form_submit_button(
            "Submit", type="primary", use_container_width=True
        )

        if submitted:
          try:
            if sample_login[username_input] == pwd:
              st.session_state.logged_in = True
              st.session_state.username = username_input
              st.rerun()
            else:
              st.warning("Invalid login. Please try again.")
          except KeyError:
            st.warning("Invalid login. Please try again.")
else:
  # 1. Initialize session state variables once
  try:
    if st.session_state.agreement == False:
      st.stop()
  except AttributeError:
    pass

  if "agreement" not in st.session_state:
    pop_up_window()

  # ==========================================
  # RESIDENT PORTAL VIEW
  # ==========================================
  if st.session_state.username == "resident1":
    st.sidebar.title("🏛️ Engage Hempstead")
    st.sidebar.caption("Resident Portal")
    st.sidebar.markdown("---")

    selected_tab = st.sidebar.selectbox(
        "How would you like to proceed?", ["Dashboard", "Projects", "About Us"]
    )

    st.sidebar.markdown("---")
    if st.sidebar.button("Log Out", use_container_width=True):
      st.session_state.logged_in = False
      st.rerun()

    # TAB 1: DASHBOARD
    if selected_tab == "Dashboard":
      st.title("📋 My Projects and Comments")
      st.markdown(
          "Here is a summary of all feedback you have submitted to municipal"
          " officials:"
      )
      st.markdown("---")

      dashboard_screen = []

      # Collect comment_list if it exists and is non-empty
      if (
          "comment_list" in st.session_state
          and st.session_state.comment_list.strip()
      ):
        dashboard_screen.append(st.session_state.comment_list)

      # Collect all dynamic comment keys (comment1, comment2, etc.)
      for element in st.session_state:
        if (
            element.startswith("comment")
            and element != "comment_list"
            and element != "count"
        ):
          comment_val = st.session_state[element]
          if isinstance(comment_val, str) and comment_val.strip():
            dashboard_screen.append(comment_val)

      if not dashboard_screen:
        st.info(" You have submitted no comments yet.")
      else:
        for project_and_comment in dashboard_screen:
          with st.container(border=True):
            st.markdown("💬 **Submitted Comment:**")
            st.write(f'"{project_and_comment}"')

    # TAB 2: PROJECTS
    elif selected_tab == "Projects":
      st.title("🏗️ Town DRI Projects")
      st.text("Choose a project to comment on below:")

      project_comment = st.selectbox(
          "Projects", list(st.session_state.dri_projects.keys())
      )

      st.markdown("---")

      if (
          project_comment
          == "Main Street & Fulton Avenue Streetscape & Pedestrian Safety"
      ):
        st.title(
            "Main Street & Fulton Avenue Streetscape & Pedestrian Safety: "
            + st.session_state.dri_projects[
                "Main Street & Fulton Avenue Streetscape & Pedestrian Safety"
            ]
        )
        st.text(
            "This project upgrades sidewalks, crosswalks, lighting, and street"
            " design along major downtown corridors to make walking safer and"
            " more vibrant."
        )
        handle_comments()
      elif (
          project_comment
          == "New Downtown Pedestrian Plaza & Helen Keller Way Pocket Park"
      ):
        st.title(
            "New Downtown Pedestrian Plaza & Helen Keller Way Pocket Park: "
            + st.session_state.dri_projects[
                "New Downtown Pedestrian Plaza & Helen Keller Way Pocket"
                " Park"
            ]
        )
        st.text(
            "The Helen Keller Way Pocket Park is a new project to turn a street"
            " in downtown Hempstead, NY into a safe space for people to walk,"
            " sit, and relax."
        )
        handle_comments()
      elif project_comment == "Denton Green Park Improvements":
        st.title(
            "Denton Green Park Improvements: "
            + st.session_state.dri_projects["Denton Green Park Improvements"]
        )
        st.text(
            "This project enhances local park facilities, landscaping, and"
            " amenities to provide better recreational spaces for families and"
            " residents."
        )
        handle_comments()
      elif project_comment == "Mirschel Park Community Improvements & Recreation":
        st.title(
            "Mirschel Park Community Improvements & Recreation: "
            + st.session_state.dri_projects[
                "Mirschel Park Community Improvements & Recreation"
            ]
        )
        st.text(
            "This initiative upgrades Mirschel Park with better recreational"
            " equipment, improved lighting, and community-focused spaces."
        )
        handle_comments()
      elif (
          project_comment
          == "Mixed-Use Infill Development (Fulton Ave / Parking Lot"
          " Redevelopment)"
      ):
        st.title(
            "Mixed-Use Infill Development (Fulton Ave / Parking Lot"
            " Redevelopment):"
            f" {st.session_state.dri_projects['Mixed-Use Infill Development (Fulton Ave / Parking Lot Redevelopment)']}"
        )
        st.text(
            "This project transforms underused parking lots along Fulton Avenue"
            " into vibrant new apartment and retail buildings to bring more foot"
            " traffic downtown."
        )
        handle_comments()
      elif project_comment == "Workforce Center and Innovation Hub":
        st.title(
            "Workforce Center and Innovation Hub: "
            + st.session_state.dri_projects[
                "Workforce Center and Innovation Hub"
            ]
        )
        st.text(
            "This initiative establishes a local training and resource center"
            " to help residents build job skills, find employment, and support"
            " local entrepreneurs."
        )
        handle_comments()
      elif (
          project_comment
          == "African American Museum of Nassau County (AAMNC) Expansion"
      ):
        st.title(
            "African American Museum of Nassau County (AAMNC) Expansion: "
            + st.session_state.dri_projects[
                "African American Museum of Nassau County (AAMNC) Expansion"
            ]
        )
        st.text(
            "This project expands the museum's facilities and exhibits to"
            " better celebrate cultural heritage and host community programs."
        )
        handle_comments()
      elif (
          project_comment
          == "Village Public Library First Floor Renovation & Reading Garden"
      ):
        st.title(
            "Village Public Library First Floor Renovation & Reading Garden:"
            f" {st.session_state.dri_projects['Village Public Library First Floor Renovation & Reading Garden']}"
        )
        st.text(
            "This initiative modernizes the library's ground floor and adds a"
            " peaceful outdoor reading garden for community learning and events."
        )
        handle_comments()
      else:
        st.title(
            "Small-Business Improvement & Facade Grants: "
            + st.session_state.dri_projects[
                "Small-Business Improvement & Facade Grants"
            ]
        )
        st.text(
            "This project provides financial support to local shop owners to"
            " fix up their storefronts, update signage, and attract more"
            " customers."
        )
        handle_comments()

    # TAB 3: ABOUT US (Only displays when selected!)
    elif selected_tab == "About Us":
      st.title("ℹ️ About Us")
      with st.container(border=True):
        st.text(
            "Engage Hempstead gives you the 411 on the community's projects"
            " and allows you to comment on them! Please keep your comments as"
            " respectful and formal as possible. Thank you for choosing Engage"
            " Hempstead!"
        )

  # ==========================================
  # LAWMAKER PORTAL VIEW (Updated with Status Controls)
  # ==========================================
  else:
    st.sidebar.title("🏛️ Lawmaker Portal")
    st.sidebar.caption("Municipal Review Access")
    st.sidebar.markdown("---")

    lawmaker_tab = st.sidebar.radio(
        "Navigation", ["📋 View Comments", "🛠️ Manage Project Statuses"]
    )

    st.sidebar.markdown("---")
    if st.sidebar.button("Log Out", use_container_width=True):
      st.session_state.logged_in = False
      st.rerun()

    if lawmaker_tab == "📋 View Comments":
      st.title("🏛️ Lawmaker Review Dashboard")
      st.markdown("---")
      st.subheader("📋 All Submitted Public Commentary")

      comments_found = False

      # Check comment_list
      if (
          "comment_list" in st.session_state
          and st.session_state.comment_list.strip()
      ):
        comments_found = True
        with st.container(border=True):
          st.markdown("💬 **Resident Feedback:**")
          st.write(f'"{st.session_state.comment_list}"')

      # Check dynamic comment keys
      for element in st.session_state:
        if (
            element.startswith("comment")
            and element != "comment_list"
            and element != "count"
        ):
          comment_val = st.session_state[element]
          if isinstance(comment_val, str) and comment_val.strip():
            comments_found = True
            with st.container(border=True):
              st.markdown("💬 **Resident Feedback:**")
              st.write(f'"{comment_val}"')

      if not comments_found:
        st.info("No public commentary submitted yet.")

    elif lawmaker_tab == "🛠️ Manage Project Statuses":
      st.title("🏛️ Project Status Manager")
      st.markdown("---")
      st.subheader("📋 Update Official Project Statuses")

      for project_name, current_status in st.session_state.dri_projects.items():
        with st.container(border=True):
          st.markdown(f"**{project_name}**")
          status_options = ["Planning", "In Progress", "Complete"]
          current_index = (
              status_options.index(current_status)
              if current_status in status_options
              else 0
          )

          new_status = st.selectbox(
              f"Status for {project_name}",
              status_options,
              index=current_index,
              key=f"status_select_{project_name}",
          )

          if new_status != current_status:
            st.session_state.dri_projects[project_name] = new_status
            st.success(f"Successfully updated status to '{new_status}'!")
            st.rerun()