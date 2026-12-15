// get the ninja-keys element
const ninja = document.querySelector('ninja-keys');

// add the home and posts menu items
ninja.data = [{
    id: "nav-home",
    title: "Home",
    section: "Navigation",
    handler: () => {
      window.location.href = "/";
    },
  },{id: "nav-about",
          title: "About",
          description: "",
          section: "Navigation",
          handler: () => {
            window.location.href = "/about/";
          },
        },{id: "nav-publications",
          title: "Publications",
          description: "Peer-reviewed papers. Underlined name marks my authorship.",
          section: "Navigation",
          handler: () => {
            window.location.href = "/publications/";
          },
        },{id: "nav-projects",
          title: "Projects",
          description: "Research and engineering work, organised by degree stage.",
          section: "Navigation",
          handler: () => {
            window.location.href = "/projects/";
          },
        },{id: "nav-experience",
          title: "Experience",
          description: "Internships and education, most recent first.",
          section: "Navigation",
          handler: () => {
            window.location.href = "/experience/";
          },
        },{id: "news-two-papers-accepted-to-iros-2026-langgap-first-author-and-aion-co-author",
          title: '🎉 Two papers accepted to IROS 2026: LangGap (first author) and AION (co-author)....',
          description: "",
          section: "News",},{id: "news-completed-my-vla-algorithm-internship-at-honor-humanoid-robot",
          title: 'Completed my VLA algorithm internship at Honor (humanoid robot).',
          description: "",
          section: "News",},{id: "projects-honor-humanoid-real-robot-rl-for-vla",
          title: 'Honor Humanoid: Real-Robot RL for VLA',
          description: "VLA Algorithm Engineer Intern at Honor. Built a human-in-the-loop real-robot SFT / RL pipeline for Honor&#39;s self-developed humanoid robot — smooth teleoperator takeover, an intervention-driven data pipeline, and a distributed Actor–Learner–Robot learning loop.",
          section: "Projects",handler: () => {
              window.location.href = "/projects/0_honor_internship/";
            },},{id: "projects-langgap-vla-language-understanding-benchmark",
          title: 'LangGap: VLA Language Understanding Benchmark',
          description: "Accepted at IROS 2026. Designed a systematic semantic perturbation evaluation framework revealing that state-of-the-art VLA models ignore language instructions despite high benchmark scores. Proposed multi-task same-scene training approach and constructed augmented dataset for fine-tuning.",
          section: "Projects",handler: () => {
              window.location.href = "/projects/1_vla_benchmark/";
            },},{id: "projects-aion-aerial-indoor-object-goal-navigation",
          title: 'AION: Aerial Indoor Object-Goal Navigation',
          description: "Accepted at IROS 2026. End-to-end dual-policy RL framework for vision-based aerial ObjectNav without external localization or global maps. Evaluated on AI2-THOR and IsaacSim.",
          section: "Projects",handler: () => {
              window.location.href = "/projects/2_objectnav_drone/";
            },},{id: "projects-vision-language-navigation-on-autonomous-drone",
          title: 'Vision-Language Navigation on Autonomous Drone',
          description: "Built a robust pipeline to generate various 3D paths in the Habitat simulator. Overcame challenges of the simulator initially designed only for ground robots by designing a robust 3D navigation algorithm and obstacle detection method. Trained a strong and general policy for drone navigation.",
          section: "Projects",handler: () => {
              window.location.href = "/projects/3_vln_drone/";
            },},{id: "projects-frontier-based-autonomous-exploration-vehicle",
          title: 'Frontier-Based Autonomous Exploration Vehicle',
          description: "Led a team to develop an autonomous exploration system using ROS2 and LiDAR. Implemented SLAM algorithms including Cartographer and Navigation2 for real-time mapping and path planning. Integrated YOLOv11 for object detection and deployed the complete system on embedded hardware.",
          section: "Projects",handler: () => {
              window.location.href = "/projects/4_exploration_vehicle/";
            },},{id: "projects-tenth-legion-one-commander-and-the-agents-it-leads",
          title: 'Tenth Legion: One Commander and the Agents It Leads',
          description: "You give the order. The legion gets it done. Tenth Legion is a team of AI agents that lives on your Mac, led by one commander, and the commander is the only one you talk to. Say roughly what you want. It finds the right project, briefs the agents, sets several to work at once, follows them through, and calls the job done only when the result passes its checks. When you say nothing, it still checks your messages and uses idle time for work worth doing. With memory and self-evolution, it knows you better the more you use it.",
          section: "Projects",handler: () => {
              window.location.href = "/projects/tenth-legion/";
            },},{
        id: 'social-email',
        title: 'email',
        section: 'Socials',
        handler: () => {
          window.open("mailto:%79%75%63%68%65%6E%68%6F%75%32%38%37@%6F%75%74%6C%6F%6F%6B.%63%6F%6D", "_blank");
        },
      },{
        id: 'social-github',
        title: 'GitHub',
        section: 'Socials',
        handler: () => {
          window.open("https://github.com/YC11Hou", "_blank");
        },
      },{
        id: 'social-linkedin',
        title: 'LinkedIn',
        section: 'Socials',
        handler: () => {
          window.open("https://www.linkedin.com/in/yuchen-hou-115025355", "_blank");
        },
      },{
        id: 'social-scholar',
        title: 'Google Scholar',
        section: 'Socials',
        handler: () => {
          window.open("https://scholar.google.com/citations?user=4oFdrl8AAAAJ", "_blank");
        },
      },{
      id: 'light-theme',
      title: 'Change theme to light',
      description: 'Change the theme of the site to Light',
      section: 'Theme',
      handler: () => {
        setThemeSetting("light");
      },
    },
    {
      id: 'dark-theme',
      title: 'Change theme to dark',
      description: 'Change the theme of the site to Dark',
      section: 'Theme',
      handler: () => {
        setThemeSetting("dark");
      },
    },
    {
      id: 'system-theme',
      title: 'Use system default theme',
      description: 'Change the theme of the site to System Default',
      section: 'Theme',
      handler: () => {
        setThemeSetting("system");
      },
    },];
