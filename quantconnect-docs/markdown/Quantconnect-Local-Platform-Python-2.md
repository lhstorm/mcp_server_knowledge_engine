# Quantconnect-Local-Platform-Python-2

*Source: Quantconnect-Local-Platform-Python-2.pdf*
*Total Pages: 138*
*Processed: 2025-06-20 10:52:57*

---


## Page 1

Learn to use
QuantConnect
and Explore
Features

## Page 2

LOCAL PLATFORM
Quant Research
On-Premise
Securely deploy quantitative
strategies on-premise with
proprietary datasets.


## Page 3

Table of Content
1 Key Concepts
1.1 Getting Started
1.2 Features
1.3 Deployment Targets
2 Installation
2.1 Install on Windows
2.2 Install on macOS
2.3 Install on Linux
3 Development Environment
3.1 Authentication
3.2 Organization Workspaces
3.3 Configuration
3.4 Autocomplete
3.5 Collaboration
3.6 LEAN Engine Versions
3.7 Synchronization
3.8 Resource Management
3.9 Packages and Libraries
3.10 Working With VS Code
4 Private Cloud
5 Projects
5.1 Getting Started
5.2 Files
5.3 Shared Libraries
5.4 Version Control
6 Datasets
6.1 Getting Started
6.2 Downloading Data
6.3 Alpha Vantage
6.4 Polygon
7 Backtesting
7.1 Getting Started
7.2 Deployment
7.3 Results
7.4 Debugging
7.5 Troubleshooting
8 Research
8.1 Getting Started
8.2 Deployment

## Page 4

9 Optimization
9.1 Getting Started
10 Live Trading
10.1 Getting Started
11 Object Store

## Page 5

Key Concepts
Key Concepts
Key Concepts > Getting Started
Key Concepts
Getting Started
QUANTCONNECT LOCAL PLATFORM
Guide through creating a project, running your first backtest,
and live algo trading in QuantConnect Local
Platform.

The Local Platform enables you to seamlessly develop quant strategies on-premise and in QuantConnect Cloud,
getting the best of both environments. With Local Platform, you can harness your local version control,
autocomplete, and coding tools with the full power of a scalable cloud at your finger tips. We intend to
keep
complete feature parity with our cloud environment, allowing you to harness cloud or local datasets to
power on-
premise quantitative research.

We encourage a hybrid “cloud + localˮ workflow, so you can use right tool for each stage of your development
process. With the Local Platform, you can create, debug, and run projects on premise while using your own
on-site
tools. With the Cloud Platform you can deploy backtests at scale and harness our massive data
library at low cost.

Follow these steps to create a new trading algorithm and backtest it in QuantConnect Cloud:

1.

Install Local Platform
.

2. Open
Visual Studio Code.

3. In the Initialization Checklist panel, click
Login to QuantConnect
.


## Page 6

4. In the Visual Studio Code window, click
Open
.

5. On the Code Extension Login page, click
Grant Access
.

6. In VS Code, in the Select Workspace panel, click
Pull Organization Workspace
.

7. In the Pull QuantConnect Organization Workspace window, click the cloud workspace (
organization
) that
you want to pull.

8. In the Pull QuantConnect Organization Workspace window, create a directory to serve as the organization
workspace and then click
Select
.

If you are running Docker on Windows using the legacy Hyper-V backend instead of the new WSL 2 backend,
you need to enable file sharing for your temporary directories and for your organization workspace. To do so,
open your Docker settings, go to
Resources > File Sharing
and add
C: / Users /
/ AppData / Local / Temp
and
your organization workspace path to the list. Click
Apply & Restart
after making the required changes.

9. In the Open Project panel, click
Create Project
.

10. Enter the project name and then press
Enter
.

Congratulations! You just created your first local project.

11. In the top-right corner of VS Code, click
Build
and then click
Backtest
.

The backtest results page displays your algorithmʼs performance over the backtest period.


## Page 8

Key Concepts > Features
Key Concepts
Features
Introduction
There are 5 tiers of organizations and each tier has its own set of features on Local Platform. To accommodate the
growth of your trading skills and business, you can
adjust the tier of your organization
at any time.

Hybrid Workflow
The Local Platform lets you run backtests, deploy research notebooks, and deploy live algorithms on your local
machine and in QuantConnect Cloud. This is the best of both environments, letting you use your local hardware or
our scalable cloud systems.

Version Control
The Local Platform syncs your local and cloud project files. If you pull your cloud projects to your local machine,
you can use your own version control systems to track project changes.

Self-Sovereign Security
The Local Platform offers you the ability to take ownership of your project security. On the Institution tier, you can
create local projects without pushing them to QuantConnect Cloud.

Custom LEAN Images
With the Local Platform, you can use custom images of the LEAN to add extensions or fixes at your convenience,
and then run these images with the Local Platform interface.

On-Premise Compute
Out of the box, the Local Platform enables you to run backtests, optimizations, research notebooks, and deploy
live algorithms on a local computer or single server.

Private Cloud
Build your own private cloud cluster on private hardware or clouds. The Private Cloud add-on allows scaling the
Local Platform to serve multiple engineers on thin clients, like laptops, with powerful work servers that can be
loaded with GPUs and centralized copies of proprietary data. The Private Cloud is a much more efficient local-
cloud setup and can easily scale to large teams.

Coding
The following table shows the coding features of each platform:


## Page 9

Feature
Feature
Platform
Platform
Local Platform
Local Platform
Cloud Platform
Cloud Platform
Development
Environment
The tool you can use to edit
project files
Any IDE
Cloud-hosted VS Code
Version Control
Track file changes over time
and easily revert mistakes
Your own git systems
Access
historical project
files
through your
backtest results
Anonymous Projects
Create and edit local projects
without syncing to
QuantConnect Cloud
Self-sovereign security
Managed by
QuantConnect
Custom LEAN Versions
Build and run custom versions
of LEAN
Autocomplete
Easy-to-use tool to speed up
your development
Backtesting & Optimization
The following table shows the backtesting and optimization features of each platform:


## Page 10

Feature
Feature
Platform
Platform
Local Platform
Local Platform
Cloud Platform
Cloud Platform
Data Source
Where does the data come
from?
Licensed data
Provided by
QuantConnect
Data Maintenance
Who ensures the data is clean
and ready?
Self-maintaned
QuantConnect Team
Compute
Where is the hardware that
runs backtests?
Your compute
QuantConnect Cloud
compute
Proprietary Data
Data that's not in the Dataset
Market
Never leaves premise
Upload to cloud
Debugging
Easy-to-use tool for solving
coding errors
Live Trading
The following table shows the parameter optimization features of each platform:

Feature
Feature
Platform
Platform
Local Platform
Local Platform
Cloud Platform
Cloud Platform
Data Source
Where does the data come
from?
Licensed data
Provided by
QuantConnect
Stability
How stable is your live trading
environment?
Your local setup
Stable co-located
environment
Notifications
SMS, email, Telegram, and
webhooks

## Page 11

Key Concepts > Deployment Targets
Key Concepts
Deployment Targets
Introduction
The deployment target setting allows you to switch modes from local to cloud platforms, choosing where you run
your algorithm. Local Platform targets are denoted with blue icons and Cloud Platform targets are denoted with
gold icons.

Local
The Local Platform deployment target is your local machine. Follow these steps to set the deployment target of a
project to Local Platform:

1
.

Create a project
or
open an exisiting one
.

2
.

In the Project panel, click the
Deployment Target
field and then click
Local Platform
from the drop-down
menu.

After you set the deployment target to Local Platform, the following icons are blue:

Icon
Icon
Name
Name
Build
Backtest
Debug
Optimize
Live Trading
Backtest Results
Cloud
The Cloud Platform deployment target is a collection of servers that the QuantConnect team manages. It's the
same deployment target you use if you create projects, spin up research nodes, and deploy algorithms on the
QuantConnect website. For more information about QuantConnect Cloud, including our infrastructure and usage
quotas, see
Cloud Platform
.

Follow these steps to set the deployment target Cloud Platform:

1
.

Create a project
or
open an exisiting one
.


## Page 12

2
.

In the Project panel, click the
Deployment Target
field and then click
Cloud
from the drop-down menu.

After you set the deployment target to Cloud Platform, the following icons are gold:

Icon
Icon
Name
Name
Build
Backtest
Optimize
Live Trading
Backtest Results
Private Cloud
The Private Cloud add-on to the Local Platform enables a cluster of centrally managed servers to run work tasks
from a distributed team of users.

This is much more efficient than each quant having a full copy of data or their
own GPU resources.

A single work server can be loaded with GPUs and a centralized copy of your company's
proprietary data.

Comparison
Note the following differences between the Local Platform and Cloud Platform deployment targets.

Data
The Local Platform target uses your
on-premise data
. The Cloud Platform target has access to the data in the
Dataset Market
. Both targets enable you to
import custom datasets
.

Compute
The Local Platform target uses your on-premise hardware. The Cloud Platform target uses the QuantConnect
Cloud compute. For more information about the backtesting, research, and live trading nodes in QuantConnect
Cloud, see
Resources
.

Management
The Local Platform target is under the management of your on-premise team. The Cloud Platform target is under
the management of the QuantConnect team.

Hardware Procurement
The Local Platform target uses your on-premise hardware, so it requires you to procure and management your
own hardware. The Cloud Platform target uses the hardware in QuantConnect Cloud, so you don't need to procure
or manage any of the hardware.


## Page 14

Installation
Installation
It takes 10 minutes to install Local Platform and about 1 hour to download the latest LEAN image. The Local Platform
requires Docker. When you launch Local Platform, we scan for Docker and prompt you to install it to continue. We
run all algorithms in a Docker container to avoid installing any dependencies on your computer.

Install on Windows
Install on macOS
Install on Linux
See Also
LEAN CLI

## Page 15

Installation > Install on Windows
Installation
Install on Windows
Introduction
It takes 10 minutes to install Local Platform and about 1 hour to download the latest LEAN image. The Local Platform
requires Docker. When you launch Local Platform, we scan for Docker and prompt you to install it to continue. We
run all algorithms in a Docker container to avoid installing any dependencies on your computer.

Requirements
Windows systems must meet the following minimum requirements to run Local Platform:

A 64-bit processor
4 GB RAM or more
Windows 10, version 1903 or higher (released May 2019)
Hardware virtualization enabled in the BIOS
60 GB hard drive or more
You need an internet connection for things like downloading updates, collaborating with team members, and
syncing your projects with QuantConnect Cloud. Trading Firm and Institution organizations can run local backtests
and research notebooks without an internet connection for up to 24 hours.

Install Docker
If you run the LEAN engine locally with QuantConnect Local Platform, LEAN executes in a Docker container.

These
Docker containers contain a minimal Linux-based operating system, the LEAN engine, and all the packages
available to you on QuantConnect.com.

It is therefore required to install Docker if you plan on using QuantConnect
Local Platform to run the LEAN engine locally.

Follow these steps to install Docker:

1
.

Follow the
Install Docker Desktop on Windows
tutorial in the Docker documentation.

As you install docker, enable WSL 2 features.

2
.

Restart your computer.

3
.

If Docker prompts you that the WSL 2 installation is incomplete, follow the instructions in the dialog shown by
Docker to finish the WSL 2 installation.

4
.

Open PowerShell with adminstrator privledges and run:

$ wsl --update

## Page 16

By default, Docker doesn't automatically start when your computer starts.

So, when you run the LEAN engine with
QuantConnect Local Platform for the first time after starting your computer, you must manually start Docker.

To
automatically start Docker, open the Docker Desktop application, click
Settings > General
, and
then enable the
Start Docker Desktop when you log in
check box.

Install Local Platform
Follow these steps to install Local Platform:

1
.

Install Docker
.

2
.

Open a terminal and download the latest LEAN image.

$ docker pull quantconnect/lean
It takes about an hour to download the image. While it's downloading, continue to the next step. When you
use Local Platform, it automatically pulls the latest LEAN image if your current version is more than a week
old.

3
.

Install Visual Studio Code
.

4
.

Install Local Platform
.

If you open Visual Studio Code and it asks you to log in to QuantConnect, you successfully installed Local Platform.

Next Steps
After you install Local Platform, follow these steps:

1
.

Log in to your
account
.

2
.

Set up your first
organization workspace
.

3
.

Install the Python stubs
for autocomplete.

Troubleshooting
The following sections explain how to solve some issues you may encounter while installing Local Platform.


## Page 17

Docker with WSL 2 Features
When you download Docker Desktop, you need to select the
Enable WSL 2 Features
check box. After you install
Docker and restart your computer, if Docker prompts you that the WSL 2 installation is incomplete, follow the
instructions in the dialog shown by Docker to finish the WSL 2 installation.

Windows Security
If you can't synchonize your workpace, follow these steps to configure controlled folder access on your computer:

1
.

Press the
Windows
key to open the Start Menu.

2
.

In the search bar, enter "Ransomware protection" and then press
Enter
.

3
.

On the Ransomware protection page, enable controlled folder access.

4
.

Click
Allow an app through Controlled folder access
.

5
.

Click
Add an allowed app
and then click
Recently blocked apps
from the drop-down menu.

6
.

Allow lean.exe.

Docker Not Found
If you have Docker installed but the Local Platform can't detect it, update your
Executable Path: Docker
setting
to
be the path to your Docker executable.

LEAN CLI Account Syncronization
Local Platform and the LEAN CLI share your login credentials. If you log in to your account on Local Platform or the
LEAN CLI, you log into that account for both Local Platform and the LEAN CLI.

Further Support
For further support with installing Local Platform,
contact us
.


## Page 18

Installation > Install on macOS
Installation
Install on macOS
Introduction
It takes 10 minutes to install Local Platform and about 1 hour to download the latest LEAN image. The Local Platform
requires Docker. When you launch Local Platform, we scan for Docker and prompt you to install it to continue. We
run all algorithms in a Docker container to avoid installing any dependencies on your computer.

Requirements
Mac systems must meet the following minimum requirements to run Local Platform:

Mac hardware from 2010 or newer with an Intel processor
macOS 10.14 or newer (Mojave, Catalina, or Big Sur)
4 GB RAM or more
60 GB hard drive or more
You need an internet connection for things like downloading updates, collaborating with team members, and
syncing your projects with QuantConnect Cloud. Trading Firm and Institution organizations can run local backtests
and research notebooks without an internet connection for up to 24 hours.

Install Docker
If you run the LEAN engine locally with QuantConnect Local Platform, LEAN executes in a Docker container.

These
Docker containers contain a minimal Linux-based operating system, the LEAN engine, and all the packages
available to you on QuantConnect.com.

It is therefore required to install Docker if you plan on using QuantConnect
Local Platform to run the LEAN engine locally.

To install Docker, see
Install Docker Desktop on Mac
in the Docker documentation.

Install Local Platform
Follow these steps to install Local Platform:

1
.

Install Docker
.

2
.

Open a terminal and download the latest LEAN image.

$ docker pull quantconnect/lean
It takes about an hour to download the image. While it's downloading, continue to the next step. When you
use Local Platform, it automatically pulls the latest LEAN image if your current version is more than a week
old.


## Page 19

3
.

Install Visual Studio Code
.

4
.

Install Local Platform
.

If you open Visual Studio Code and it asks you to log in to QuantConnect, you successfully installed Local Platform.

Next Steps
After you install Local Platform, follow these steps:

1
.

Log in to your
account
.

2
.

Set up your first
organization workspace
.

3
.

Install the Python stubs
for autocomplete.

Troubleshooting
The following sections explain how to solve some issues you may encounter while installing Local Platform.

Docker Not Found
If you have Docker installed but the Local Platform can't detect it, update your
Executable Path: Docker
setting
to
be the path to your Docker executable.

LEAN CLI Account Syncronization
Local Platform and the LEAN CLI share your login credentials. If you log in to your account on Local Platform or the
LEAN CLI, you log into that account for both Local Platform and the LEAN CLI.

Further Support
For further support with installing Local Platform,
contact us
.


## Page 20

Installation > Install on Linux
Installation
Install on Linux
Introduction
It takes 10 minutes to install Local Platform and about 1 hour to download the latest LEAN image. The Local Platform
requires Docker. When you launch Local Platform, we scan for Docker and prompt you to install it to continue. We
run all algorithms in a Docker container to avoid installing any dependencies on your computer.

Requirements
Linux systems must meet the following minimum requirements to run Local Platform:

4 GB RAM or more
60 GB hard drive or more
You need an internet connection for things like downloading updates, collaborating with team members, and
syncing your projects with QuantConnect Cloud. Trading Firm and Institution organizations can run local backtests
and research notebooks without an internet connection for up to 24 hours.

Install Docker
If you run the LEAN engine locally with QuantConnect Local Platform, LEAN executes in a Docker container.

These
Docker containers contain a minimal Linux-based operating system, the LEAN engine, and all the packages
available to you on QuantConnect.com.

It is therefore required to install Docker if you plan on using QuantConnect
Local Platform to run the LEAN engine locally.

To install, see
Install Docker Desktop on Linux
in the Docker documentation.

Install Local Platform
Follow these steps to install Local Platform:

1
.

Install Docker
.

2
.

Open a terminal and download the latest LEAN image.

$ docker pull quantconnect/lean
It takes about an hour to download the image. While it's downloading, continue to the next step. When you
use Local Platform, it automatically pulls the latest LEAN image if your current version is more than a week
old.

3
.

Install Visual Studio Code
.


## Page 21

4
.

Install Local Platform
.

If you open Visual Studio Code and it asks you to log in to QuantConnect, you successfully installed Local Platform.

Next Steps
After you install Local Platform, follow these steps:

1
.

Log in to your
account
.

2
.

Set up your first
organization workspace
.

3
.

Install the Python stubs
for autocomplete.

Troubleshooting
The following sections explain how to solve some issues you may encounter while installing Local Platform.

Docker Not Found
If you have Docker installed but the Local Platform can't detect it, update your
Executable Path: Docker
setting
to
be the path to your Docker executable.

LEAN CLI Account Syncronization
Local Platform and the LEAN CLI share your login credentials. If you log in to your account on Local Platform or the
LEAN CLI, you log into that account for both Local Platform and the LEAN CLI.

Further Support
For further support with installing Local Platform,
contact us
.


## Page 22

Development Environment
Development Environment
Development Environment > Authentication
Development Environment
Authentication
Introduction
To use Local Platform, you need to grant it access to your QuantConnect account.

Log In
Follow these steps to log in to Local Platform:

1
.

Log in to the Algorithm Lab.

2
.

Start Docker Desktop.

3
.

Open Visual Studio Code.

4
.

In the left navigation menu, click the
QuantConnect
icon.

5
.

The Project panel checks the following requirements on your local machine. If any of the checks fail, see the
related documentation.

LEAN CLI is installed
.

Docker is installed and running
.

You are logged in to QuantConnect.

6
.

In the Initialization Checklist panel, click
Login to QuantConnect
.

7
.

In the Visual Studio Code window, click
Open
.


## Page 23

8
.

On the Code Extension Login page, click
Grant Access
.

Log Out
Follow these steps to log out of Local Platform:

1
.

Open Visual Studio Code.

2
.

Press
F1
.

3
.

Enter
QuantConnect: Logout of QuantConnect
and then press
Enter
.

Troubleshooting
Local Platform and the LEAN CLI share your login credentials. If you log in to your account on Local Platform or the
LEAN CLI, you log into that account for both Local Platform and the LEAN CLI.


## Page 24

Development Environment > Organization Workspaces
Development Environment
Organization Workspaces
Introduction
An organization workspace is a directory that contains a
data
directory, a Lean configuration file, and all your
project files from one of your organizations. You can have a separate organization workspace directory for each
organization you're a member of on QuantConnect. These directories need a
data
directory and a Lean
configuration file in order to run the LEAN engine on your local machine.

Pull Cloud Organization Workspaces
Follow these steps to pull one of your
cloud organization workspaces
and set it as your local organization
workspace:

1
.

Log in to Local Platform
.

2
.

In the left navigation menu, click the
QuantConnect
icon.

3
.

In the Select Workspace panel, click
Pull Organization Workspace
.

4
.

In the Pull QuantConnect Organization Workspace window, click the cloud workspace (
organization
) that
you want to pull.

5
.

In the Pull QuantConnect Organization Workspace window, create a directory to serve as the organization
workspace and then click
Select
.


## Page 25

It takes a few minutes to create a new organization workspace directory and populate it with the
the initial file
structure
. After the organization workspace is populated with the initial file structure, it pulls
your cloud project
files
.

If you are running Docker on Windows using the legacy Hyper-V backend instead of the new WSL 2 backend, you
need to enable file sharing for your temporary directories and for your organization workspace.

To do so, open
your Docker settings, go to
Resources > File Sharing
and add
C: / Users / <username> / AppData / Local / Temp
and your organization workspace path to the list.

Click
Apply & Restart
after making the required changes.

Change Organization Workspaces
Follow these steps to change organization workspaces:

1
.

Log in to Local Platform
.

2
.

In the left navigation menu, click the
QuantConnect
icon.

3
.

If a project is already open,
close it
.

4
.

In the Open Project panel, click
Change
.

5
.

Pull a cloud workspace
.

Directory Structure
The organization workspace directory initially has following structure:


## Page 26

.

├── data/
│   ├── alternative/
│   ├── crypto/
│   ├── equity/
│   ├── ...

│   ├── market-hours/
│   ├── option/
│   ├── symbol-properties/
│   └── readme.md
│── storage/
└── lean.json
These files contain the following content:

File/Directory
File/Directory
Description
Description
data /
This directory contains the local data that LEAN uses
to run locally. This directory is comes with
sample
data from the QuantConnect/Lean repository
. As you
download additional data
from the dataset market,
it's stored in this directory. Each organization
workspace has its own
data
directory because each
organization has its own data licenses.

storage /
This directory contains the
Object Store
data that
LEAN uses to run locally.

lean.json
This file contains the Lean configuration that is used
when running the LEAN engine locally. The
configuration is stored as JSON with support for both
single-line and multiline comments. The Lean
configuration file is based on the
Launcher/config.json
file from the Lean repository.

When you create a new organization workspace, the
latest version of this file is downloaded and stored on
your local drive.

As you add
projects
, the project files are added to your organization workspace directory. If you create and use
shared libraries
in your projects, the library files are added to a
Library
directory in your organization workspace.


## Page 27

Development Environment > Configuration
Development Environment
Configuration
Introduction
The Local Platform is configured by extension settings in VS Code and by the LEAN Engine settings. Change these
settings at any time to suit your needs.

Extension Settings
Follow these steps to view the settings of the Local Platform extension:

1
.

Open VS Code.

2
.

In the top navigation bar, click
File > Preferences > Settings
.

3
.

On the Settings page, in the left navigation menu, click
Extensions > QuantConnect
.

The following table describes each setting:

Name
Name
Description
Description
Executable Path: Docker
A path to the Docker installation you want to use.

Executable Path: Lean
A path to the LEAN CLI executable you want to use.

Lean: Init
A path to the current organization workspace.

Sync: Local And Cloud Projects
Yes
to synchronize cloud and local projects.

Otherwise,
No
.

No
is only available for Institution
organizations.

User: Preferred Language
The programming language to use when creating
new projects.

Py
for Python or
C#
for C#.

LEAN Settings
The Lean configuration contains settings for locally running the LEAN engine.

This configuration is created in the
lean.json
file when you pull or create an
organization workspace
.

The configuration is stored as JSON, with
support for both single-line and multiline comments.

The Lean configuration file is based on the
Launcher / config.json
file from the Lean GitHub repository.

When you
pull or create an organization workspace, the latest version of this file is downloaded and stored in your
organization workspace.

Before the file is stored, some properties are automatically removed because the Local
Platform automatically sets them.

The Local Platform can update most of the values of the
lean.json
file. The following table shows the configuration

## Page 28

settings that you need to manually adjust in the
lean.json
file if you want to change their values:

Name
Name
Description
Description
Default
Default
show-missing-data-logs
Log missing data files. This is
useful for debugging.

true
algorithm-manager-time-loop-m
aximum
The maximum amount of time the
algorithm can spend in a single
time loop
.

20
maximum-warmup-history-days-l
ook-back
The maximum number of days of
data the history provider will
provide during
warm-up
in live
trading. The history provider
expects older data to be on disk.

5
maximum-chart-series
The maximum number of chart
series you can create in
backtests.

30
maximum-data-points-per-chart
-series
The maximum number of data
points you can add to a chart
series in backtests.

1,000,000

## Page 29

Development Environment > Autocomplete
Development Environment
Autocomplete
Introduction
Intellisense is a GUI tool in your code files that shows auto-completion options and presents the members that are
accessible from the current object. The tool works by searching for the statement that you're typing, given the
context. You can use Intellisense to auto-complete method names and object attributes. When you use it, a pop-up
displays in the IDE with the following information:

Member type
Member description
The parameters that the method accepts (if the member is a method)
Use Intellisense to speed up your algorithm development. It works with all of the default class members in Lean,
but it doesn't currently support class names or user-defined objects.

Install Python Stubs
Before you use autocomplete, you may need to follow these steps to get the latest Python stubs:

1
.

Open Local Platform.

2
.

Press
F1
.

3
.

Enter "Python: Select Interpreter".

4
.

Press
Enter
.

5
.

If a project is open, click
Select at workspace level
.

The Select Interpreter window shows the path to your Python executable path. It's the path next to the
star
icon.

6
.

Open a terminal and run
<pythonExecutablePath> -m pip install quantconnect-stubs
.

$ D:\python-3.10\python.exe -m pip install quantconnect-stubs --upgrade
Use Autocomplete
Follow these steps to use autocomplete:


## Page 30

1
.

Open a project
.

2
.

Type the first few characters of a variable, function, class, or class member that you want to autocomplete
(for example,
self.set
or
SimpleMovingAverage.Upda
).

3
.

Press
CTRL+Space
.

If there are class members that match the characters you provided, a list of class members displays.

4
.

Select the class member that you want to autocomplete.

The rest of the class member name is automatically written in the code file.


## Page 31

Development Environment > Collaboration
Development Environment
Collaboration
Introduction
Project collaboration is a real-time coding experience with other members of your team. Collaborating can speed
up your development time. By working with other members in an organization, members within the organization
can specialize in different parts of the project. On Local Platform, you can collaborate with your remote team
members.

Video Demo
When there are multiple people working on the same project, the cursor of each member is visible in the IDE and
all file changes occur in real-time for everyone. The following video demonstrates the collaboration feature:

Add Team Members
You need to own the project to add team members to it.

Follow these steps to add team members to a project:

1
.

Open the project
.

2
.

In the left navigation menu, click the
QuantConnect
icon.

3
.

In the Collaborate section of the Project panel, click
Add Collaborator
.

4
.

Click the
Select User...

field and then click a member from the drop-down menu.

5
.

If you want to give the member
control of the project's live deployments
, select the
Live Control
check box.

6
.

Click
Add User
.

The member you add receives an email with a link to the project.

If the project has a
shared library
, the collaborator can access the project, but not the library. To grant them
access to the library, add them as a collaborator to the library project.

Collaborator Quotas
The number of members you can add to a project depends on your
organization's tier
. The following table shows

## Page 32

the number of collaborators each tier can have per project:

Tier
Tier
Collaborators per Project
Collaborators per Project
Free
Unsupported
Quant Researcher
Unsupported
Team
10
Trading Firm
Unlimited
Institution
Unlimited
Toggle Live Control
You need to have added a member to the project to toggle their live control of the project.

Follow these steps to enable and disable live control for a team member:

1
.

Open the project
.

2
.

In the left navigation menu, click the
QuantConnect
icon.

3
.

In the Collaborate section of the Project panel, click the profile image of the team member.

4
.

Click the
Live Control
check box.

5
.

Click
Save Changes
.

Remove Team Members
Follow these steps to remove a team member from a project you own:

1
.

Open the project
.

2
.

In the left navigation menu, click the
QuantConnect
icon.

3
.

In the Collaborate section of the Project panel, click the profile image of the team member.

4
.

Click
Remove User
.

To remove yourself as a collaborator from a project you don't own,
delete the project
.


## Page 33

Development Environment > LEAN Engine Versions
Development Environment
LEAN Engine Versions
Introduction
The latest master branch on the LEAN GitHub repository is the default engine branch that runs backtests, research
notebooks, and live trading algorithms. The latest version of LEAN is generally the safest as it includes all bug
fixes.

Change Branches
Follow these steps to change the LEAN engine branch that runs your backtests and live trading algorithms:

1
.

Open a project
.

2
.

In the left navigation menu, click the
QuantConnect
icon.

3
.

In the Project panel, click the
LEAN Engine
field and then click a branch from the drop-down menu.

4
.

(Optional)
Click
About Version
to display the branch description.

5
.

If you want to always use the master branch, select the
Always use Master Branch
check box.

6
.

Click
Select
.

Changing the Lean engine branch only affects the current project. If you
create a new project
, the new project will
use the master branch by default.

Custom Branches
To create and use custom versions of LEAN, see
Custom Docker Images
.


## Page 34

Development Environment > Synchronization
Development Environment
Synchronization
Introduction
Unless you are working on an anonymous project, Local Platform automatically syncs your local project files with
QuantConnect Cloud. Every time you save a file, Local Platform saves the changes in your local project and in the
cloud version of the project.

Anonymous Projects
Anonymous projects are projects that are on your local machine and not synced with QuantConnect Cloud. These
types of projects are only available for members in Institution organizations. Anonymous projects provide
organizations the opportunity to take ownership of their projects security.

Supported File Types
When you save your local projects and push them to QuantConnect Cloud, it only pushes the Python, C#, and
notebook files in your project. Projects can contain many other file types like
json
,
csv
, and
html
, but Local
Platform only pushes your
py
,
cs
, and
ipynb
files.


## Page 35

Development Environment > Resource Management
Development Environment
Resource Management
Introduction
The Resources panel shows all of the backtest, research, and live trading nodes that Local Platform can use or is
already using.

The
In Use By
column displays the owner and name of the project using the node.

View Resources
To view the Resources panel,
open a project
and then, in the left navigation menu, click the
QuantConnect
icon.

The Resources panel is at the bottom of the Project panel.

Stop Nodes
To stop a node, open the Resources panel and then click the
stop
button next to the node.


## Page 36

Development Environment > Packages and Libraries
Development Environment
Packages and Libraries
Introduction
Libraries (or packages) are third-party software that you can use in your projects. You can use many of the
available open-source libraries to complement the classes and methods that you create. Libraries reduce your
development time because it's faster to use a pre-built, open-source library than to write the functionality.

Libraries can be used in backtesting, research, and live trading. The environments support various libraries for
machine learning, plotting, and data processing. As members often request new libraries, we frequently add new
libraries to the underlying docker image that runs the Lean engine.

This feature is primarily for Python algorithms as not all Python libraries are compatible with each other. We've
bundled together different sets of libraries into distinct environments. To use the libraries of an environment, set
the environment in your project and add the relevant
import
statement of a library at the top of your file.

Set Environment
Follow these steps to set the library environment:

1
.

Open a project
.

2
.

In the left navigation menu, click the
QuantConnect
icon.

3
.

In the Project panel, click the
Python Foundation
field and then select an environment from the drop-down
menu.

Default Environment
The default environment supports the following libraries:

absl-py                                 2.1.0
accelerate                              0.34.2
adagio                                  0.2.6
aesara                                  2.9.4
aiohappyeyeballs                        2.4.4
aiohttp                                 3.11.10
aiosignal                               1.3.1
aiosqlite                               0.20.0
alembic                                 1.14.0
alibi-detect                            0.12.0
alphalens-reloaded                      0.4.5
altair                                  5.5.0
anaconda-anon-usage                     0.4.4
annotated-types                         0.7.0
anyio                                   4.7.0
aplr                                    10.8.0
appdirs                                 1.4.4
apricot-select                          0.6.1
arch                                    7.2.0
archspec                                0.2.3
argon2-cffi                             23.1.0
argon2-cffi-bindings                    21.2.0
PY

## Page 37

argon2-cffi-bindings                    21.2.0
arrow                                   1.3.0
arviz                                   0.20.0
astropy                                 7.0.0
astropy-iers-data                       0.2024.12.9.0.36.21
asttokens                               3.0.0
astunparse                              1.6.3
async-lru                               2.0.4
attrs                                   24.2.0
Authlib                                 1.3.2
autograd                                1.7.0
autograd-gamma                          0.5.0
autokeras                               2.0.0
autoray                                 0.7.0
ax-platform                             0.4.3
babel                                   2.16.0
bayesian-optimization                   2.0.0
beautifulsoup4                          4.12.3
bleach                                  6.2.0
blinker                                 1.9.0
blis                                    0.7.11
blosc2                                  2.7.1
bokeh                                   3.6.2
boltons                                 23.0.0
botorch                                 0.12.0
Bottleneck                              1.4.2
Brotli                                  1.0.9
cachetools                              5.5.0
captum                                  0.7.0
catalogue                               2.0.10
catboost                                1.2.7
category-encoders                       2.6.4
causal-conv1d                           1.5.0.post8
certifi                                 2024.8.30
cesium                                  0.12.1
cffi                                    1.17.1
chardet                                 5.2.0
charset-normalizer                      3.3.2
check-shapes                            1.1.1
chronos-forecasting                     1.4.1
clarabel                                0.9.0
click                                   8.1.7
clikit                                  0.6.2
cloudpathlib                            0.20.0
cloudpickle                             3.1.0
cmdstanpy                               1.2.4
colorama                                0.4.6
colorcet                                3.1.0
colorlog                                6.9.0
colorlover                              0.3.0
colour                                  0.1.5
comm                                    0.2.2
conda                                   24.9.2
conda-content-trust                     0.2.0
conda-libmamba-solver                   24.9.0
conda-package-handling                  2.3.0
conda_package_streaming                 0.10.0
confection                              0.1.5
cons                                    0.4.6
contourpy                               1.3.1
control                                 0.10.1
copulae                                 0.7.9
copulas                                 0.12.0
coreforecast                            0.0.15
cramjam                                 2.9.0
crashtest                               0.3.1
creme                                   0.6.1
cryptography                            43.0.0
cucim-cu12                              24.8.0
cuda-python                             12.6.2.post1
cudf-cu12                               24.8.3
cufflinks                               0.17.3
cugraph-cu12                            24.8.0

## Page 38

cuml-cu12                               24.8.0
cuproj-cu12                             24.8.0
cupy-cuda12x                            13.3.0
cuspatial-cu12                          24.8.0
cuvs-cu12                               24.8.0
cuxfilter-cu12                          24.8.0
cvxopt                                  1.3.2
cvxportfolio                            1.4.0
cvxpy                                   1.6.0
cycler                                  0.12.1
cymem                                   2.0.10
Cython                                  3.0.11
darts                                   0.31.0
dash                                    2.9.3
dash-core-components                    2.0.0
dash_cytoscape                          1.0.2
dash-html-components                    2.0.0
dash-table                              5.0.0
dask                                    2024.7.1
dask-cuda                               24.8.2
dask-cudf-cu12                          24.8.3
dask-expr                               1.1.9
databricks-sdk                          0.38.0
dataclasses-json                        0.6.7
datasets                                2.21.0
datashader                              0.16.3
deap                                    1.4.1
debugpy                                 1.8.9
decorator                               5.1.1
deepmerge                               2.0
defusedxml                              0.7.1
Deprecated                              1.2.15
deprecation                             2.1.0
dgl                                     2.1.0
dill                                    0.3.8
dimod                                   0.12.17
dirtyjson                               1.0.8
diskcache                               5.6.3
distributed                             2024.7.1
distributed-ucxx-cu12                   0.39.1
distro                                  1.9.0
dm-tree                                 0.1.8
docker                                  7.1.0
docutils                                0.21.2
DoubleML                                0.9.0
dropstackframe                          0.1.1
dtreeviz                                2.2.2
dtw-python                              1.5.3
dwave-cloud-client                      0.13.1
dwave-drivers                           0.4.4
dwave-gate                              0.3.2
dwave-greedy                            0.3.0
dwave-hybrid                            0.6.12
dwave-inspector                         0.5.1
dwave-inspectorapp                      0.3.3
dwave-neal                              0.6.0
dwave_networkx                          0.8.15
dwave-ocean-sdk                         8.0.1
dwave-optimization                      0.3.0
dwave-preprocessing                     0.6.6
dwave-samplers                          1.3.0
dwave-system                            1.26.0
dwave-tabu                              0.5.0
dwavebinarycsp                          0.3.0
ecos                                    2.0.14
einops                                  0.8.0
einx                                    0.3.0
EMD-signal                              1.6.4
empyrical-reloaded                      0.5.11
en-core-web-md                          3.7.1
en-core-web-sm                          3.7.1
et_xmlfile                              2.0.0
etuples                                 0.3.9

## Page 39

etuples                                 0.3.9
exchange_calendars                      4.6
executing                               2.1.0
faiss-cpu                               1.9.0.post1
Farama-Notifications                    0.0.4
fastai                                  2.7.18
fastai2                                 0.0.30
fastcore                                1.7.26
fastdownload                            0.0.7
fasteners                               0.19
fastjsonschema                          2.21.1
fastparquet                             2024.11.0
fastprogress                            1.0.3
fastrlock                               0.8.2
fasttext                                0.9.3
feature-engine                          1.6.2
featuretools                            1.31.0
filelock                                3.16.1
filetype                                1.2.0
findiff                                 0.10.2
FixedEffectModel                        0.0.5
FlagEmbedding                           1.2.11
Flask                                   3.1.0
flatbuffers                             24.3.25
fonttools                               4.55.2
formulaic                               1.0.2
fqdn                                    1.5.1
frozendict                              2.4.2
frozenlist                              1.5.0
fs                                      2.4.16
fsspec                                  2024.6.1
fugue                                   0.9.1
future                                  1.0.0
fuzzy-c-means                           1.7.2
gast                                    0.6.0
gatspy                                  0.3
gensim                                  4.3.3
geopandas                               1.0.1
gevent                                  24.11.1
gitdb                                   4.0.11
GitPython                               3.1.43
gluonts                                 0.16.0
google-ai-generativelanguage            0.6.10
google-api-core                         2.24.0
google-api-python-client                2.154.0
google-auth                             2.36.0
google-auth-httplib2                    0.2.0
google-generativeai                     0.8.3
google-pasta                            0.2.0
googleapis-common-protos                1.66.0
gpflow                                  2.9.2
gplearn                                 0.4.2
gpytorch                                1.13
graphene                                3.4.3
graphql-core                            3.2.5
graphql-relay                           3.2.0
graphviz                                0.20.3
greenlet                                3.1.1
grpcio                                  1.68.1
grpcio-status                           1.68.1
gunicorn                                23.0.0
gym                                     0.26.2
gym-notices                             0.0.8
gymnasium                               1.0.0
h11                                     0.14.0
h2o                                     3.46.0.6
h5netcdf                                1.4.1
h5py                                    3.12.1
hmmlearn                                0.3.3
holidays                                0.62
holoviews                               1.20.0
homebase                                1.0.1
hopcroftkarp                            1.2.5
html5lib                                1.1

## Page 40

html5lib                                1.1
httpcore                                1.0.7
httplib2                                0.22.0
httpstan                                4.13.0
httpx                                   0.28.1
huggingface-hub                         0.26.5
hurst                                   0.0.5
hvplot                                  0.11.1
hyperopt                                0.2.7
ibm-cloud-sdk-core                      3.22.0
ibm-platform-services                   0.59.0
idna                                    3.7
iisignature                             0.24
ijson                                   3.3.0
imageio                                 2.36.1
imbalanced-learn                        0.12.4
immutabledict                           4.2.1
importlib_metadata                      8.5.0
importlib_resources                     6.4.5
iniconfig                               2.0.0
injector                                0.22.0
interface-meta                          1.3.0
interpret                               0.6.7
interpret-core                          0.6.7
ipykernel                               6.29.5
ipympl                                  0.9.4
ipython                                 8.30.0
ipython-genutils                        0.2.0
ipywidgets                              8.1.5
isoduration                             20.11.0
itsdangerous                            2.2.0
jax                                     0.4.35
jaxlib                                  0.4.35
jaxtyping                               0.2.19
jedi                                    0.19.2
Jinja2                                  3.1.4
jiter                                   0.8.2
joblib                                  1.3.2
json5                                   0.10.0
jsonpatch                               1.33
jsonpath-ng                             1.7.0
jsonpointer                             2.1
jsonschema                              4.23.0
jsonschema-specifications               2024.10.1
jupyter                                 1.1.1
jupyter_ai                              2.28.2
jupyter_ai_magics                       2.28.3
jupyter_bokeh                           4.0.5
jupyter_client                          8.6.3
jupyter-console                         6.6.3
jupyter_core                            5.7.2
jupyter-events                          0.10.0
jupyter-lsp                             2.2.5
jupyter-resource-usage                  1.1.0
jupyter_server                          2.14.2
jupyter_server_proxy                    4.4.0
jupyter_server_terminals                0.5.3
jupyterlab                              4.3.2
jupyterlab_pygments                     0.3.0
jupyterlab_server                       2.27.3
jupyterlab_widgets                      3.0.13
kagglehub                               0.3.4
kaleido                                 0.2.1
keras                                   3.7.0
keras-hub                               0.18.1
keras-nlp                               0.18.1
keras-rl                                0.4.2
keras-tcn                               3.5.0
keras-tuner                             1.4.7
kiwisolver                              1.4.7
kmapper                                 2.1.0
korean-lunar-calendar                   0.3.1
kt-legacy                               1.0.5

## Page 41

langchain                               0.2.17
langchain-community                     0.2.19
langchain-core                          0.2.43
langchain-text-splitters                0.2.4
langcodes                               3.5.0
langsmith                               0.1.147
language_data                           1.3.0
lark                                    1.2.2
lazy_loader                             0.4
lazypredict                             0.2.14a1
libclang                                18.1.1
libmambapy                              1.5.8
libucx-cu12                             1.15.0.post2
lifelines                               0.30.0
lightgbm                                4.5.0
lightning                               2.4.0
lightning-utilities                     0.11.9
lime                                    0.2.0.1
line_profiler                           4.2.0
linear-operator                         0.5.3
linkify-it-py                           2.0.3
livelossplot                            0.5.5
llama-cloud                             0.1.6
llama-index                             0.12.2
llama-index-agent-openai                0.4.0
llama-index-cli                         0.4.0
llama-index-core                        0.12.5
llama-index-embeddings-openai           0.3.1
llama-index-indices-managed-llama-cloud 0.6.3
llama-index-legacy                      0.9.48.post4
llama-index-llms-openai                 0.3.3
llama-index-multi-modal-llms-openai     0.3.0
llama-index-program-openai              0.3.1
llama-index-question-gen-openai         0.3.0
llama-index-readers-file                0.4.1
llama-index-readers-llama-parse         0.4.0
llama-parse                             0.5.17
llvmlite                                0.42.0
locket                                  1.0.0
logical-unification                     0.4.6
loguru                                  0.7.3
lxml                                    5.3.0
lz4                                     4.3.3
Mako                                    1.3.8
mamba-ssm                               2.2.4
MAPIE                                   0.9.1
marisa-trie                             1.2.1
Markdown                                3.7
markdown-it-py                          3.0.0
MarkupSafe                              3.0.2
marshmallow                             3.23.1
matplotlib                              3.7.5
matplotlib-inline                       0.1.7
mdit-py-plugins                         0.4.2
mdurl                                   0.1.2
menuinst                                2.1.2
mgarch                                  0.3.0
miniKanren                              1.0.3
minorminer                              0.2.15
mistune                                 3.0.2
ml-dtypes                               0.4.1
mlflow                                  2.18.0
mlflow-skinny                           2.18.0
mlforecast                              0.15.1
mljar-scikit-plot                       0.3.12
mljar-supervised                        1.1.9
mlxtend                                 0.23.3
mmh3                                    2.5.1
modin                                   0.26.1
mplfinance                              0.12.10b0
mpmath                                  1.3.0
msgpack                                 1.1.0
multidict                               6.1.0

## Page 42

multidict                               6.1.0
multipledispatch                        1.0.0
multiprocess                            0.70.16
multitasking                            0.0.11
murmurhash                              1.0.11
mypy-extensions                         1.0.0
namex                                   0.0.8
narwhals                                1.17.0
nbclient                                0.10.1
nbconvert                               7.16.4
nbformat                                5.10.4
ndindex                                 1.9.2
nest-asyncio                            1.6.0
networkx                                3.4.2
neural-tangents                         0.6.5
neuralprophet                           0.9.0
nfoursid                                1.0.1
ngboost                                 0.5.1
ninja                                   1.11.1.2
nixtla                                  0.6.4
nltk                                    3.9.1
nolds                                   0.6.1
nose                                    1.3.7
notebook                                7.3.1
notebook_shim                           0.2.4
numba                                   0.59.1
numerapi                                2.19.1
numexpr                                 2.10.2
numpy                                   1.26.4
nvidia-cublas-cu12                      12.4.5.8
nvidia-cuda-cupti-cu12                  12.4.127
nvidia-cuda-nvrtc-cu12                  12.4.127
nvidia-cuda-runtime-cu12                12.4.127
nvidia-cudnn-cu12                       9.3.0.75
nvidia-cufft-cu12                       11.2.1.3
nvidia-curand-cu12                      10.3.5.147
nvidia-cusolver-cu12                    11.6.1.9
nvidia-cusparse-cu12                    12.3.1.170
nvidia-nccl-cu12                        2.21.5
nvidia-nvjitlink-cu12                   12.4.127
nvidia-nvtx-cu12                        12.4.127
nvtx                                    0.2.10
nx-cugraph-cu12                         24.8.0
oauthlib                                3.2.2
openai                                  1.57.0
opencv-contrib-python-headless          4.10.0.84
opencv-python                           4.10.0.84
openpyxl                                3.1.5
opentelemetry-api                       1.28.2
opentelemetry-sdk                       1.28.2
opentelemetry-semantic-conventions      0.49b2
opt_einsum                              3.4.0
optree                                  0.13.1
optuna                                  4.1.0
orjson                                  3.10.12
ortools                                 9.9.3963
osqp                                    0.6.7.post3
overrides                               7.7.0
packaging                               24.1
pandas                                  2.1.4
pandas-flavor                           0.6.0
pandas_market_calendars                 4.4.2
pandas_ta                               0.3.14b0
pandocfilters                           1.5.1
panel                                   1.5.4
param                                   2.1.1
parso                                   0.8.4
partd                                   1.4.2
pastel                                  0.2.1
pathos                                  0.3.2
patsy                                   1.0.1
pbr                                     6.1.0
peewee                                  3.17.3
peft                                    0.13.2

## Page 43

peft                                    0.13.2
penaltymodel                            1.1.0
PennyLane                               0.39.0
PennyLane_Lightning                     0.39.0
PennyLane-qiskit                        0.36.0
persim                                  0.3.7
pexpect                                 4.9.0
pgmpy                                   0.1.26
pillow                                  10.4.0
pingouin                                0.5.5
pip                                     24.2
platformdirs                            3.10.0
plotly                                  5.24.1
plotly-resampler                        0.10.0
plucky                                  0.4.3
pluggy                                  1.5.0
ply                                     3.11
pmdarima                                2.0.4
polars                                  1.16.0
pomegranate                             1.1.1
POT                                     0.9.5
pox                                     0.3.5
ppft                                    1.7.6.9
pprofile                                2.2.0
preshed                                 3.0.9
prometheus_client                       0.21.1
prompt_toolkit                          3.0.48
propcache                               0.2.1
prophet                                 1.1.6
proto-plus                              1.25.0
protobuf                                5.29.1
psutil                                  5.9.8
ptyprocess                              0.7.0
PuLP                                    2.9.0
pure_eval                               0.2.3
py-cpuinfo                              9.0.0
py-heat                                 0.0.6
py-heat-magic                           0.0.2
py_lets_be_rational                     1.0.1
py_vollib                               1.0.1
py4j                                    0.10.9.7
pyaml                                   24.9.0
pyarrow                                 16.1.0
pyasn1                                  0.6.1
pyasn1_modules                          0.4.1
pybind11                                2.13.6
pycaret                                 3.3.2
pycosat                                 0.6.6
pycparser                               2.21
pyct                                    0.5.0
pydantic                                2.9.2
pydantic_core                           2.23.4
PyDMD                                   2024.12.1
pyerfa                                  2.0.1.5
pyfolio-reloaded                        0.9.8
Pygments                                2.18.0
PyJWT                                   2.10.1
pykalman                                0.9.7
pylev                                   1.4.0
pylibcugraph-cu12                       24.8.0
pylibraft-cu12                          24.8.1
pyluach                                 2.2.0
pymannkendall                           1.4.3
pymc                                    5.19.0
pymdptoolbox                            4.0b3
pynndescent                             0.5.13
pynvjitlink-cu12                        0.4.0
pynvml                                  11.4.1
pyod                                    2.0.2
pyogrio                                 0.10.0
Pyomo                                   6.8.2
pyparsing                               3.2.0
pypdf                                   5.1.0

## Page 44

pyportfolioopt                          1.5.6
pyproj                                  3.7.0
PyQt6                                   6.7.1
PyQt6-Qt6                               6.7.3
PyQt6_sip                               13.9.0
pyrb                                    1.0.1
pyre-extensions                         0.0.32
pyro-api                                0.1.2
pyro-ppl                                1.9.1
pysimdjson                              6.0.2
PySocks                                 1.7.1
pyspnego                                0.11.2
pystan                                  3.10.0
pytensor                                2.26.4
pytest                                  8.3.4
pytest-runner                           6.0.1
python-dateutil                         2.9.0.post0
python-json-logger                      2.0.7
python-statemachine                     2.5.0
pytorch-forecasting                     1.2.0
pytorch-ignite                          0.5.1
pytorch-lightning                       2.4.0
pytorch-tabnet                          4.1.0
pytz                                    2024.2
pyvinecopulib                           0.6.5
pyviz_comms                             3.0.3
PyWavelets                              1.7.0
PyYAML                                  6.0.2
pyzmq                                   26.2.0
qdldl                                   0.1.7.post4
qiskit                                  1.2.4
qiskit-aer                              0.15.1
qiskit-ibm-provider                     0.11.0
qiskit-ibm-runtime                      0.34.0
quadprog                                0.1.13
quantecon                               0.7.2
QuantLib                                1.36
QuantStats                              0.0.64
raft-dask-cu12                          24.8.1
rapids-dask-dependency                  24.8.0
rauth                                   0.7.3
ray                                     2.40.0
Rbeast                                  0.1.23
referencing                             0.35.1
regex                                   2024.11.6
requests                                2.32.3
requests_ntlm                           1.3.0
requests-oauthlib                       1.3.1
requests-toolbelt                       1.0.0
rfc3339-validator                       0.1.4
rfc3986-validator                       0.1.1
rich                                    13.9.4
ripser                                  0.6.10
Riskfolio-Lib                           6.1.1
riskparityportfolio                     0.6.0
river                                   0.21.0
rmm-cu12                                24.8.2
rpds-py                                 0.22.3
rsa                                     4.9
ruamel.yaml                             0.18.6
ruamel.yaml.clib                        0.2.8
ruptures                                1.1.9
rustworkx                               0.15.1
safetensors                             0.4.5
SALib                                   1.5.1
schemdraw                               0.15
scikeras                                0.13.0
scikit-base                             0.7.8
scikit-image                            0.22.0
scikit-learn                            1.4.2
scikit-learn-extra                      0.3.0
scikit-optimize                         0.10.2
scikit-plot                             0.3.7

## Page 45

scikit-plot                             0.3.7
scikit-tda                              1.1.1
scipy                                   1.11.4
scs                                     3.2.7
sdeint                                  0.3.0
seaborn                                 0.13.2
Send2Trash                              1.8.3
sentence-transformers                   3.3.1
setuptools                              73.0.1
setuptools-scm                          8.1.0
shap                                    0.46.0
shapely                                 2.0.6
Shimmy                                  2.0.0
simpervisor                             1.0.0
simplejson                              3.19.3
simpy                                   4.1.1
six                                     1.17.0
sklearn-json                            0.1.0
sktime                                  0.26.0
slicer                                  0.0.8
smart-open                              7.0.5
smmap                                   5.0.1
sniffio                                 1.3.1
sortedcontainers                        2.4.0
soupsieve                               2.6
spacy                                   3.7.5
spacy-legacy                            3.0.12
spacy-loggers                           1.0.5
SQLAlchemy                              2.0.36
sqlparse                                0.5.3
srsly                                   2.5.0
ssm                                     0.0.1
stable_baselines3                       2.4.0
stack-data                              0.6.3
stanio                                  0.5.1
statsforecast                           2.0.0
statsmodels                             0.14.4
stevedore                               5.4.0
stochastic                              0.6.0
stockstats                              0.6.2
stopit                                  1.1.2
striprtf                                0.0.26
stumpy                                  1.13.0
symengine                               0.13.0
sympy                                   1.13.1
ta                                      0.11.0
ta-lib                                  0.5.1
tables                                  3.10.1
tabulate                                0.8.10
tadasets                                0.2.1
tbats                                   1.1.3
tblib                                   3.0.0
tenacity                                8.5.0
tensorboard                             2.18.0
tensorboard-data-server                 0.7.2
tensorboardX                            2.6.2.2
tensorflow                              2.18.0
tensorflow-addons                       0.23.0
tensorflow_decision_forests             1.11.0
tensorflow-io-gcs-filesystem            0.37.1
tensorflow-probability                  0.25.0
tensorflow-text                         2.18.0
tensorly                                0.9.0
tensorrt                                10.7.0
tensorrt_cu12                           10.7.0
tensorrt-cu12-bindings                  10.7.0
tensorrt-cu12-libs                      10.7.0
tensortrade                             1.0.3
termcolor                               2.5.0
terminado                               0.18.1
tf_keras                                2.18.0
tf2jax                                  0.3.6
thinc                                   8.2.5
threadpoolctl                           3.5.0

## Page 46

threadpoolctl                           3.5.0
thundergbm                              0.3.17
tifffile                                2024.9.20
tigramite                               5.2.6.7
tiktoken                                0.8.0
tinycss2                                1.4.0
tinygrad                                0.10.0
tokenizers                              0.20.3
toml                                    0.10.2
toolz                                   0.12.1
torch                                   2.5.1
torch_cluster                           1.6.3
torch-geometric                         2.6.1
torch_scatter                           2.1.2
torch_sparse                            0.6.18
torch_spline_conv                       1.2.2
torchdata                               0.10.0
torchmetrics                            1.6.0
torchvision                             0.20.1
tornado                                 6.4.2
TPOT                                    0.12.2
tqdm                                    4.66.5
traitlets                               5.14.3
transformers                            4.46.3
treelite                                4.3.0
triad                                   0.9.8
triton                                  3.1.0
truststore                              0.8.0
tsdownsample                            0.1.3
tsfel                                   0.1.9
tsfresh                                 0.20.2
tslearn                                 0.6.3
tweepy                                  4.14.0
typeguard                               2.13.3
typer                                   0.9.4
typer-config                            1.4.2
types-python-dateutil                   2.9.0.20241206
typing_extensions                       4.12.2
typing-inspect                          0.9.0
tzdata                                  2024.2
uc-micro-py                             1.0.3
ucx-py-cu12                             0.39.2
ucxx-cu12                               0.39.1
umap-learn                              0.5.7
update-checker                          0.18.0
uri-template                            1.3.0
uritemplate                             4.1.1
urllib3                                 2.2.3
utilsforecast                           0.2.10
wasabi                                  1.1.3
wcwidth                                 0.2.13
weasel                                  0.4.1
webargs                                 8.6.0
webcolors                               24.11.1
webencodings                            0.5.1
websocket-client                        1.8.0
websockets                              14.1
Werkzeug                                3.1.3
wheel                                   0.44.0
widgetsnbextension                      4.0.13
window_ops                              0.0.15
woodwork                                0.31.0
wordcloud                               1.9.4
wrapt                                   1.16.0
wurlitzer                               3.1.1
x-transformers                          1.42.24
xarray                                  2024.11.0
xarray-einstats                         0.8.0
xgboost                                 2.1.3
xlrd                                    2.0.1
XlsxWriter                              3.2.0
xxhash                                  3.5.0
xyzservices                             2024.9.0

## Page 47

Legacy Environment
The Legacy environment provides a backwards compatability environment for compatibility with
Keras < 3
,
Tensorflow 2.14.1
, and
Pydantic
. This environment supports the following libraries:

yarl                                    1.18.3
ydf                                     0.9.0
yellowbrick                             1.5
yfinance                                0.2.50
zict                                    3.0.0
zipp                                    3.21.0
zope.event                              5.0
zope.interface                          7.2
zstandard                               0.23.0
absl-py                                 2.1.0
accelerate                              0.34.2
adagio                                  0.2.6
aesara                                  2.9.4
aiohappyeyeballs                        2.4.4
aiohttp                                 3.11.10
aiosignal                               1.3.1
aiosqlite                               0.20.0
alembic                                 1.14.0
alibi-detect                            0.12.0
alphalens-reloaded                      0.4.5
altair                                  5.5.0
anaconda-anon-usage                     0.4.4
annotated-types                         0.7.0
antlr4-python3-runtime                  4.9.3
anyio                                   4.7.0
aplr                                    10.8.0
appdirs                                 1.4.4
apricot-select                          0.6.1
arch                                    7.2.0
archspec                                0.2.3
argon2-cffi                             23.1.0
argon2-cffi-bindings                    21.2.0
arrow                                   1.3.0
arviz                                   0.20.0
astropy                                 7.0.0
astropy-iers-data                       0.2024.12.9.0.36.21
asttokens                               3.0.0
astunparse                              1.6.3
async-lru                               2.0.4
attrs                                   24.2.0
Authlib                                 1.3.2
autograd                                1.7.0
autograd-gamma                          0.5.0
autokeras                               2.0.0
autoray                                 0.7.0
ax-platform                             0.4.3
babel                                   2.16.0
bayesian-optimization                   2.0.0
beautifulsoup4                          4.12.3
bleach                                  6.2.0
blinker                                 1.9.0
blis                                    0.7.11
blosc2                                  2.7.1
bokeh                                   3.6.2
boltons                                 23.0.0
botorch                                 0.12.0
Bottleneck                              1.4.2
Brotli                                  1.0.9
cachetools                              5.5.0
captum                                  0.7.0
catalogue                               2.0.10
catboost                                1.2.7
PY

## Page 48

catboost                                1.2.7
category-encoders                       2.6.4
causal-conv1d                           1.5.0.post8
certifi                                 2024.8.30
cesium                                  0.12.1
cffi                                    1.17.1
chardet                                 5.2.0
charset-normalizer                      3.3.2
check-shapes                            1.1.1
chronos-forecasting                     1.4.1
clarabel                                0.9.0
click                                   8.1.7
clikit                                  0.6.2
cloudpathlib                            0.20.0
cloudpickle                             3.1.0
cmdstanpy                               1.2.4
colorama                                0.4.6
colorcet                                3.1.0
colorlog                                6.9.0
colorlover                              0.3.0
colour                                  0.1.5
comm                                    0.2.2
conda                                   24.9.2
conda-content-trust                     0.2.0
conda-libmamba-solver                   24.9.0
conda-package-handling                  2.3.0
conda_package_streaming                 0.10.0
confection                              0.1.5
cons                                    0.4.6
contourpy                               1.3.1
control                                 0.10.1
copulae                                 0.7.9
copulas                                 0.12.0
coreforecast                            0.0.15
cramjam                                 2.9.0
crashtest                               0.3.1
creme                                   0.6.1
cryptography                            43.0.0
cucim-cu12                              24.8.0
cuda-python                             12.6.2.post1
cudf-cu12                               24.8.3
cufflinks                               0.17.3
cugraph-cu12                            24.8.0
cuml-cu12                               24.8.0
cuproj-cu12                             24.8.0
cupy-cuda12x                            13.3.0
cuspatial-cu12                          24.8.0
cuvs-cu12                               24.8.0
cuxfilter-cu12                          24.8.0
cvxopt                                  1.3.2
cvxportfolio                            1.4.0
cvxpy                                   1.6.0
cycler                                  0.12.1
cymem                                   2.0.10
Cython                                  3.0.11
darts                                   0.31.0
dash                                    2.9.3
dash-core-components                    2.0.0
dash_cytoscape                          1.0.2
dash-html-components                    2.0.0
dash-table                              5.0.0
dask                                    2024.7.1
dask-cuda                               24.8.2
dask-cudf-cu12                          24.8.3
dask-expr                               1.1.9
databricks-sdk                          0.38.0
dataclasses-json                        0.6.7
datasets                                2.17.1
datashader                              0.16.3
deap                                    1.4.1
debugpy                                 1.8.9
decorator                               5.1.1
deepmerge                               2.0

## Page 49

deepmerge                               2.0
defusedxml                              0.7.1
Deprecated                              1.2.15
deprecation                             2.1.0
dgl                                     2.1.0
dill                                    0.3.8
dimod                                   0.12.17
dirtyjson                               1.0.8
diskcache                               5.6.3
distributed                             2024.7.1
distributed-ucxx-cu12                   0.39.1
distro                                  1.9.0
dm-tree                                 0.1.8
docker                                  7.1.0
docutils                                0.21.2
DoubleML                                0.9.0
dropstackframe                          0.1.1
dtreeviz                                2.2.2
dtw-python                              1.5.3
dwave-cloud-client                      0.13.1
dwave-drivers                           0.4.4
dwave-gate                              0.3.2
dwave-greedy                            0.3.0
dwave-hybrid                            0.6.12
dwave-inspector                         0.5.1
dwave-inspectorapp                      0.3.3
dwave-neal                              0.6.0
dwave_networkx                          0.8.15
dwave-ocean-sdk                         8.0.1
dwave-optimization                      0.3.0
dwave-preprocessing                     0.6.6
dwave-samplers                          1.3.0
dwave-system                            1.26.0
dwave-tabu                              0.5.0
dwavebinarycsp                          0.3.0
ecos                                    2.0.14
einops                                  0.7.0
einx                                    0.3.0
EMD-signal                              1.6.4
empyrical-reloaded                      0.5.11
en-core-web-md                          3.7.1
en-core-web-sm                          3.7.1
et_xmlfile                              2.0.0
etuples                                 0.3.9
exchange_calendars                      4.6
executing                               2.1.0
faiss-cpu                               1.9.0.post1
Farama-Notifications                    0.0.4
fastai                                  2.7.18
fastai2                                 0.0.30
fastcore                                1.7.26
fastdownload                            0.0.7
fasteners                               0.19
fastjsonschema                          2.21.1
fastparquet                             2024.11.0
fastprogress                            1.0.3
fastrlock                               0.8.2
fasttext                                0.9.3
feature-engine                          1.6.2
featuretools                            1.31.0
filelock                                3.16.1
filetype                                1.2.0
findiff                                 0.10.2
FixedEffectModel                        0.0.5
FlagEmbedding                           1.2.11
FLAML                                   2.3.3
Flask                                   3.1.0
flatbuffers                             24.3.25
fonttools                               4.55.2
formulaic                               1.0.2
fqdn                                    1.5.1
frozendict                              2.4.2
frozenlist                              1.5.0
fs                                      2.4.16

## Page 50

fs                                      2.4.16
fsspec                                  2023.10.0
fugue                                   0.9.1
functime                                0.9.5
future                                  1.0.0
fuzzy-c-means                           1.7.2
gast                                    0.6.0
gatspy                                  0.3
gensim                                  4.3.3
geopandas                               1.0.1
gevent                                  24.11.1
gitdb                                   4.0.11
GitPython                               3.1.43
gluonts                                 0.14.4
google-ai-generativelanguage            0.6.10
google-api-core                         2.24.0
google-api-python-client                2.154.0
google-auth                             2.36.0
google-auth-httplib2                    0.2.0
google-auth-oauthlib                    1.0.0
google-generativeai                     0.8.3
google-pasta                            0.2.0
googleapis-common-protos                1.66.0
gpflow                                  2.9.2
gplearn                                 0.4.2
gpytorch                                1.13
graphene                                3.4.3
graphql-core                            3.2.5
graphql-relay                           3.2.0
graphviz                                0.20.3
greenlet                                3.1.1
grpcio                                  1.68.1
grpcio-status                           1.68.1
gunicorn                                23.0.0
gym                                     0.26.2
gym-notices                             0.0.8
gymnasium                               1.0.0
h11                                     0.14.0
h2o                                     3.46.0.6
h5netcdf                                1.4.1
h5py                                    3.12.1
hmmlearn                                0.3.3
holidays                                0.62
holoviews                               1.20.0
homebase                                1.0.1
hopcroftkarp                            1.2.5
html5lib                                1.1
httpcore                                1.0.7
httplib2                                0.22.0
httpstan                                4.13.0
httpx                                   0.28.1
huggingface-hub                         0.26.5
hurst                                   0.0.5
hvplot                                  0.11.1
hydra-core                              1.3.0
hyperopt                                0.2.7
ibm-cloud-sdk-core                      3.22.0
ibm-platform-services                   0.59.0
idna                                    3.7
iisignature                             0.24
ijson                                   3.3.0
imageio                                 2.36.1
imbalanced-learn                        0.12.4
immutabledict                           4.2.1
importlib-metadata                      4.13.0
importlib_resources                     6.4.5
iniconfig                               2.0.0
injector                                0.22.0
interface-meta                          1.3.0
interpret                               0.6.7
interpret-core                          0.6.7
ipykernel                               6.29.5
ipympl                                  0.9.4
ipython                                 8.30.0

## Page 51

ipython                                 8.30.0
ipython-genutils                        0.2.0
ipywidgets                              8.1.5
isoduration                             20.11.0
itsdangerous                            2.2.0
jax                                     0.4.34
jaxlib                                  0.4.34
jaxtyping                               0.2.36
jedi                                    0.19.2
Jinja2                                  3.1.4
jiter                                   0.8.2
joblib                                  1.3.2
json5                                   0.10.0
jsonpatch                               1.33
jsonpath-ng                             1.7.0
jsonpointer                             2.1
jsonschema                              4.23.0
jsonschema-specifications               2024.10.1
jupyter                                 1.1.1
jupyter_ai                              2.28.2
jupyter_ai_magics                       2.28.3
jupyter_bokeh                           4.0.5
jupyter_client                          8.6.3
jupyter-console                         6.6.3
jupyter_core                            5.7.2
jupyter-events                          0.10.0
jupyter-lsp                             2.2.5
jupyter-resource-usage                  1.1.0
jupyter_server                          2.14.2
jupyter_server_proxy                    4.4.0
jupyter_server_terminals                0.5.3
jupyterlab                              4.3.2
jupyterlab_pygments                     0.3.0
jupyterlab_server                       2.27.3
jupyterlab_widgets                      3.0.13
kagglehub                               0.3.4
kaleido                                 0.2.1
keras                                   2.14.0
keras-hub                               0.18.1
keras-nlp                               0.18.1
keras-rl                                0.4.2
keras-tcn                               3.5.0
keras-tuner                             1.4.7
kiwisolver                              1.4.7
kmapper                                 2.1.0
korean-lunar-calendar                   0.3.1
kt-legacy                               1.0.5
langchain                               0.2.17
langchain-community                     0.2.19
langchain-core                          0.2.43
langchain-text-splitters                0.2.4
langcodes                               3.5.0
langsmith                               0.1.147
language_data                           1.3.0
lark                                    1.2.2
lazy_loader                             0.4
lazypredict                             0.2.14a1
libclang                                18.1.1
libmambapy                              1.5.8
libucx-cu12                             1.15.0.post2
lifelines                               0.30.0
lightgbm                                4.5.0
lightning                               2.4.0
lightning-utilities                     0.11.9
lime                                    0.2.0.1
line_profiler                           4.2.0
linear-operator                         0.5.3
linkify-it-py                           2.0.3
livelossplot                            0.5.5
llama-cloud                             0.1.6
llama-index                             0.12.2
llama-index-agent-openai                0.4.0
llama-index-cli                         0.4.0

## Page 52

llama-index-cli                         0.4.0
llama-index-core                        0.12.5
llama-index-embeddings-openai           0.3.1
llama-index-indices-managed-llama-cloud 0.6.3
llama-index-legacy                      0.9.48.post4
llama-index-llms-openai                 0.3.3
llama-index-multi-modal-llms-openai     0.3.0
llama-index-program-openai              0.3.1
llama-index-question-gen-openai         0.3.0
llama-index-readers-file                0.4.1
llama-index-readers-llama-parse         0.4.0
llama-parse                             0.5.17
llvmlite                                0.42.0
locket                                  1.0.0
logical-unification                     0.4.6
loguru                                  0.7.3
lxml                                    5.3.0
lz4                                     4.3.3
Mako                                    1.3.8
mamba-ssm                               2.2.4
MAPIE                                   0.9.1
marisa-trie                             1.2.1
Markdown                                3.7
markdown-it-py                          3.0.0
MarkupSafe                              3.0.2
marshmallow                             3.23.1
matplotlib                              3.7.5
matplotlib-inline                       0.1.7
mdit-py-plugins                         0.4.2
mdurl                                   0.1.2
menuinst                                2.1.2
mgarch                                  0.3.0
miniKanren                              1.0.3
minorminer                              0.2.15
mistune                                 3.0.2
ml-dtypes                               0.2.0
mlflow                                  2.18.0
mlflow-skinny                           2.18.0
mlforecast                              0.15.1
mljar-scikit-plot                       0.3.12
mljar-supervised                        1.1.9
mlxtend                                 0.23.3
mmh3                                    2.5.1
modin                                   0.26.1
mplfinance                              0.12.10b0
mpmath                                  1.3.0
msgpack                                 1.1.0
multidict                               6.1.0
multipledispatch                        1.0.0
multiprocess                            0.70.16
multitasking                            0.0.11
murmurhash                              1.0.11
mypy-extensions                         1.0.0
namex                                   0.0.8
narwhals                                1.17.0
nbclient                                0.10.1
nbconvert                               7.16.4
nbformat                                5.10.4
ndindex                                 1.9.2
nest-asyncio                            1.6.0
networkx                                3.4.2
neural-tangents                         0.6.5
neuralprophet                           0.9.0
nfoursid                                1.0.1
ngboost                                 0.5.1
ninja                                   1.11.1.2
nixtla                                  0.6.4
nltk                                    3.9.1
nolds                                   0.6.1
nose                                    1.3.7
notebook                                7.3.1
notebook_shim                           0.2.4
numba                                   0.59.1
numerapi                                2.19.1

## Page 53

numerapi                                2.19.1
numexpr                                 2.10.2
numpy                                   1.26.4
nvidia-cublas-cu12                      12.1.3.1
nvidia-cuda-cupti-cu12                  12.1.105
nvidia-cuda-nvrtc-cu12                  12.1.105
nvidia-cuda-runtime-cu12                12.1.105
nvidia-cudnn-cu12                       9.1.0.70
nvidia-cufft-cu12                       11.0.2.54
nvidia-curand-cu12                      10.3.2.106
nvidia-cusolver-cu12                    11.4.5.107
nvidia-cusparse-cu12                    12.1.0.106
nvidia-nccl-cu12                        2.20.5
nvidia-nvjitlink-cu12                   12.4.127
nvidia-nvtx-cu12                        12.1.105
nvtx                                    0.2.10
nx-cugraph-cu12                         24.8.0
oauthlib                                3.2.2
omegaconf                               2.3.0
openai                                  1.57.0
opencv-contrib-python-headless          4.10.0.84
opencv-python                           4.10.0.84
openpyxl                                3.1.5
opentelemetry-api                       1.28.2
opentelemetry-sdk                       1.28.2
opentelemetry-semantic-conventions      0.49b2
opt_einsum                              3.4.0
optree                                  0.13.1
optuna                                  4.1.0
orjson                                  3.10.12
ortools                                 9.9.3963
osqp                                    0.6.7.post3
overrides                               7.7.0
packaging                               24.1
pandas                                  2.1.4
pandas-flavor                           0.6.0
pandas_market_calendars                 4.4.2
pandas_ta                               0.3.14b0
pandocfilters                           1.5.1
panel                                   1.5.4
param                                   2.1.1
parso                                   0.8.4
partd                                   1.4.2
pastel                                  0.2.1
pathos                                  0.3.2
patsy                                   1.0.1
pbr                                     6.1.0
pearl                                   2.3.12
peewee                                  3.17.3
peft                                    0.13.2
penaltymodel                            1.1.0
PennyLane                               0.39.0
PennyLane_Lightning                     0.39.0
PennyLane-qiskit                        0.36.0
persim                                  0.3.7
pexpect                                 4.9.0
pgmpy                                   0.1.26
pillow                                  10.4.0
pingouin                                0.5.5
pip                                     24.0
platformdirs                            3.10.0
plotly                                  5.24.1
plotly-resampler                        0.10.0
plucky                                  0.4.3
pluggy                                  1.5.0
ply                                     3.11
pmdarima                                2.0.4
polars                                  0.20.31
pomegranate                             1.1.1
POT                                     0.9.5
pox                                     0.3.5
ppft                                    1.7.6.9
pprofile                                2.2.0
preshed                                 3.0.9

## Page 54

preshed                                 3.0.9
prometheus_client                       0.21.1
prompt_toolkit                          3.0.48
propcache                               0.2.1
prophet                                 1.1.6
proto-plus                              1.25.0
protobuf                                4.25.5
psutil                                  5.9.8
ptyprocess                              0.7.0
PuLP                                    2.9.0
pure_eval                               0.2.3
py-cpuinfo                              9.0.0
py-heat                                 0.0.6
py-heat-magic                           0.0.2
py_lets_be_rational                     1.0.1
py_vollib                               1.0.1
py4j                                    0.10.9.7
pyaml                                   24.9.0
pyarrow                                 16.1.0
pyarrow-hotfix                          0.6
pyasn1                                  0.6.1
pyasn1_modules                          0.4.1
pybind11                                2.13.6
pycaret                                 3.3.2
pycosat                                 0.6.6
pycparser                               2.21
pyct                                    0.5.0
pydantic                                2.9.2
pydantic_core                           2.23.4
PyDMD                                   2024.12.1
pyerfa                                  2.0.1.5
pyfolio-reloaded                        0.9.8
Pygments                                2.18.0
PyJWT                                   2.10.1
pykalman                                0.9.7
pylev                                   1.4.0
pylibcugraph-cu12                       24.8.0
pylibraft-cu12                          24.8.1
pyluach                                 2.2.0
pymannkendall                           1.4.3
pymc                                    5.19.0
pymdptoolbox                            4.0b3
pynndescent                             0.5.13
pynvjitlink-cu12                        0.4.0
pynvml                                  11.4.1
pyod                                    2.0.2
pyogrio                                 0.10.0
Pyomo                                   6.8.2
pyparsing                               3.2.0
pypdf                                   5.1.0
pyportfolioopt                          1.5.6
pyproj                                  3.7.0
PyQt6                                   6.7.1
PyQt6-Qt6                               6.7.3
PyQt6_sip                               13.9.0
pyrb                                    1.0.1
pyre-extensions                         0.0.32
pyro-api                                0.1.2
pyro-ppl                                1.9.1
pysimdjson                              6.0.2
PySocks                                 1.7.1
pyspnego                                0.11.2
pystan                                  3.10.0
pytensor                                2.26.4
pytest                                  8.3.4
pytest-runner                           6.0.1
python-dateutil                         2.9.0.post0
python-dotenv                           1.0.0
python-json-logger                      2.0.7
python-statemachine                     2.5.0
pytorch-forecasting                     1.2.0
pytorch-ignite                          0.5.1
pytorch-lightning                       2.4.0

## Page 55

pytorch-lightning                       2.4.0
pytorch-tabnet                          4.1.0
pytz                                    2024.2
pyvinecopulib                           0.6.5
pyviz_comms                             3.0.3
PyWavelets                              1.7.0
PyYAML                                  6.0.2
pyzmq                                   26.2.0
qdldl                                   0.1.7.post4
qiskit                                  1.2.4
qiskit-aer                              0.15.1
qiskit-ibm-provider                     0.11.0
qiskit-ibm-runtime                      0.34.0
quadprog                                0.1.13
quantecon                               0.7.2
QuantLib                                1.36
QuantStats                              0.0.64
raft-dask-cu12                          24.8.1
rapids-dask-dependency                  24.8.0
rauth                                   0.7.3
ray                                     2.40.0
Rbeast                                  0.1.23
referencing                             0.35.1
regex                                   2024.11.6
requests                                2.32.3
requests_ntlm                           1.3.0
requests-oauthlib                       1.3.1
requests-toolbelt                       1.0.0
rfc3339-validator                       0.1.4
rfc3986-validator                       0.1.1
rich                                    13.9.4
ripser                                  0.6.10
Riskfolio-Lib                           6.1.1
riskparityportfolio                     0.6.0
river                                   0.21.0
rmm-cu12                                24.8.2
rpds-py                                 0.22.3
rsa                                     4.9
ruamel.yaml                             0.18.6
ruamel.yaml.clib                        0.2.8
ruptures                                1.1.9
rustworkx                               0.15.1
safetensors                             0.4.5
SALib                                   1.5.1
schemdraw                               0.15
scikeras                                0.13.0
scikit-base                             0.7.8
scikit-image                            0.22.0
scikit-learn                            1.4.2
scikit-learn-extra                      0.3.0
scikit-optimize                         0.10.2
scikit-plot                             0.3.7
scikit-tda                              1.1.1
scipy                                   1.11.4
scs                                     3.2.7
sdeint                                  0.3.0
seaborn                                 0.13.2
Send2Trash                              1.8.3
sentence-transformers                   3.3.1
setuptools                              65.5.0
setuptools-scm                          8.1.0
shap                                    0.46.0
shapely                                 2.0.6
Shimmy                                  2.0.0
simpervisor                             1.0.0
simplejson                              3.19.3
simpy                                   4.1.1
six                                     1.17.0
sklearn-json                            0.1.0
sktime                                  0.26.0
slicer                                  0.0.8
smart-open                              7.0.5
smmap                                   5.0.1
sniffio                                 1.3.1

## Page 56

sniffio                                 1.3.1
sortedcontainers                        2.4.0
soupsieve                               2.6
spacy                                   3.7.5
spacy-legacy                            3.0.12
spacy-loggers                           1.0.5
SQLAlchemy                              2.0.36
sqlparse                                0.5.3
srsly                                   2.5.0
ssm                                     0.0.1
stable_baselines3                       2.4.0
stack-data                              0.6.3
stanio                                  0.5.1
statsforecast                           2.0.0
statsmodels                             0.14.4
stevedore                               5.4.0
stochastic                              0.6.0
stockstats                              0.6.2
stopit                                  1.1.2
striprtf                                0.0.26
stumpy                                  1.13.0
symengine                               0.13.0
sympy                                   1.13.1
ta                                      0.11.0
ta-lib                                  0.5.1
tables                                  3.10.1
tabulate                                0.8.10
tadasets                                0.2.1
tbats                                   1.1.3
tblib                                   3.0.0
tenacity                                8.5.0
tensorboard                             2.14.1
tensorboard-data-server                 0.7.2
tensorboardX                            2.6.2.2
tensorflow                              2.14.1
tensorflow-addons                       0.23.0
tensorflow_decision_forests             1.11.0
tensorflow-estimator                    2.14.0
tensorflow-io-gcs-filesystem            0.37.1
tensorflow-probability                  0.25.0
tensorflow-ranking                      0.5.3
tensorflow-serving-api                  2.14.1
tensorflow-text                         2.18.0
tensorly                                0.9.0
tensorrt                                10.7.0
tensorrt_cu12                           10.7.0
tensorrt-cu12-bindings                  10.7.0
tensorrt-cu12-libs                      10.7.0
tensortrade                             1.0.3
termcolor                               2.5.0
terminado                               0.18.1
tf_keras                                2.18.0
tf2jax                                  0.3.6
thinc                                   8.2.5
threadpoolctl                           3.5.0
thundergbm                              0.3.17
tifffile                                2024.9.20
tigramite                               5.2.6.7
tiktoken                                0.8.0
tinycss2                                1.4.0
tinygrad                                0.10.0
tokenizers                              0.20.3
toml                                    0.10.2
toolz                                   0.12.1
torch                                   2.4.1
torch_cluster                           1.6.3
torch-geometric                         2.6.1
torch_scatter                           2.1.2
torch_sparse                            0.6.18
torch_spline_conv                       1.2.2
torchdata                               0.10.0
torchmetrics                            1.6.0
torchvision                             0.20.1
tornado                                 6.4.2

## Page 57

Autogluon Environment
The Autogluon environment provides the following libraries:

tornado                                 6.4.2
TPOT                                    0.12.2
tqdm                                    4.66.5
traitlets                               5.14.3
transformers                            4.46.3
treelite                                4.3.0
triad                                   0.9.8
triton                                  3.0.0
truststore                              0.8.0
tsdownsample                            0.1.3
tsfel                                   0.1.9
tsfresh                                 0.20.2
tslearn                                 0.6.3
tweepy                                  4.14.0
typeguard                               2.13.3
typer                                   0.9.4
typer-config                            1.4.2
types-python-dateutil                   2.9.0.20241206
typing_extensions                       4.12.2
typing-inspect                          0.9.0
tzdata                                  2024.2
uc-micro-py                             1.0.3
ucx-py-cu12                             0.39.2
ucxx-cu12                               0.39.1
umap-learn                              0.5.7
uni2ts                                  1.2.0
update-checker                          0.18.0
uri-template                            1.3.0
uritemplate                             4.1.1
urllib3                                 2.2.3
utilsforecast                           0.2.10
wasabi                                  1.1.3
wcwidth                                 0.2.13
weasel                                  0.4.1
webargs                                 8.6.0
webcolors                               24.11.1
webencodings                            0.5.1
websocket-client                        1.8.0
websockets                              14.1
Werkzeug                                3.1.3
wheel                                   0.44.0
widgetsnbextension                      4.0.13
window_ops                              0.0.15
woodwork                                0.31.0
wordcloud                               1.9.4
wrapt                                   1.14.1
wurlitzer                               3.1.1
x-transformers                          1.42.24
xarray                                  2024.11.0
xarray-einstats                         0.8.0
xgboost                                 2.1.3
xlrd                                    2.0.1
XlsxWriter                              3.2.0
xxhash                                  3.5.0
xyzservices                             2024.9.0
yarl                                    1.18.3
ydf                                     0.9.0
yellowbrick                             1.5
yfinance                                0.2.50
zict                                    3.0.0
zipp                                    3.21.0
zope.event                              5.0
zope.interface                          7.2
zstandard                               0.23.0
PY

## Page 58

absl-py                                 2.1.0
accelerate                              0.34.2
adagio                                  0.2.6
aesara                                  2.9.4
aiohappyeyeballs                        2.4.4
aiohttp                                 3.11.10
aiohttp-cors                            0.7.0
aiosignal                               1.3.1
aiosqlite                               0.20.0
alembic                                 1.14.0
alibi-detect                            0.12.0
alphalens-reloaded                      0.4.5
altair                                  5.5.0
anaconda-anon-usage                     0.4.4
annotated-types                         0.7.0
antlr4-python3-runtime                  4.9.3
anyio                                   4.7.0
aplr                                    10.8.0
appdirs                                 1.4.4
apricot-select                          0.6.1
arch                                    7.2.0
archspec                                0.2.3
argon2-cffi                             23.1.0
argon2-cffi-bindings                    21.2.0
arrow                                   1.3.0
arviz                                   0.20.0
astropy                                 7.0.0
astropy-iers-data                       0.2024.12.9.0.36.21
asttokens                               3.0.0
astunparse                              1.6.3
async-lru                               2.0.4
attrs                                   24.2.0
Authlib                                 1.3.2
autogluon                               1.2
autogluon.common                        1.2
autogluon.core                          1.2
autogluon.features                      1.2
autogluon.multimodal                    1.2
autogluon.tabular                       1.2
autogluon.timeseries                    1.2
autograd                                1.7.0
autograd-gamma                          0.5.0
autokeras                               2.0.0
autoray                                 0.7.0
ax-platform                             0.4.3
babel                                   2.16.0
bayesian-optimization                   2.0.0
beautifulsoup4                          4.12.3
bleach                                  6.2.0
blinker                                 1.9.0
blis                                    0.7.11
blosc2                                  2.7.1
bokeh                                   3.6.2
boltons                                 23.0.0
boto3                                   1.35.86
botocore                                1.35.86
botorch                                 0.12.0
Bottleneck                              1.4.2
Brotli                                  1.0.9
cachetools                              5.5.0
captum                                  0.7.0
catalogue                               2.0.10
catboost                                1.2.7
category-encoders                       2.6.4
causal-conv1d                           1.5.0.post8
certifi                                 2024.8.30
cesium                                  0.12.1
cffi                                    1.17.1
chardet                                 5.2.0
charset-normalizer                      3.3.2
check-shapes                            1.1.1
chronos-forecasting                     1.4.1
PY

## Page 59

chronos-forecasting                     1.4.1
clarabel                                0.9.0
click                                   8.1.7
clikit                                  0.6.2
cloudpathlib                            0.20.0
cloudpickle                             3.1.0
cmdstanpy                               1.2.4
colorama                                0.4.6
colorcet                                3.1.0
colorful                                0.5.6
colorlog                                6.9.0
colorlover                              0.3.0
colour                                  0.1.5
comm                                    0.2.2
conda                                   24.9.2
conda-content-trust                     0.2.0
conda-libmamba-solver                   24.9.0
conda-package-handling                  2.3.0
conda_package_streaming                 0.10.0
confection                              0.1.5
cons                                    0.4.6
contourpy                               1.3.1
control                                 0.10.1
copulae                                 0.7.9
copulas                                 0.12.0
coreforecast                            0.0.12
cramjam                                 2.9.0
crashtest                               0.3.1
creme                                   0.6.1
cryptography                            43.0.0
cucim-cu12                              24.8.0
cuda-python                             12.6.2.post1
cudf-cu12                               24.8.3
cufflinks                               0.17.3
cugraph-cu12                            24.8.0
cuml-cu12                               24.8.0
cuproj-cu12                             24.8.0
cupy-cuda12x                            13.3.0
cuspatial-cu12                          24.8.0
cuvs-cu12                               24.8.0
cuxfilter-cu12                          24.8.0
cvxopt                                  1.3.2
cvxportfolio                            1.4.0
cvxpy                                   1.6.0
cycler                                  0.12.1
cymem                                   2.0.10
Cython                                  3.0.11
darts                                   0.31.0
dash                                    2.9.3
dash-core-components                    2.0.0
dash_cytoscape                          1.0.2
dash-html-components                    2.0.0
dash-table                              5.0.0
dask                                    2024.7.1
dask-cuda                               24.8.2
dask-cudf-cu12                          24.8.3
dask-expr                               1.1.9
databricks-sdk                          0.38.0
dataclasses-json                        0.6.7
datasets                                2.21.0
datashader                              0.16.3
deap                                    1.4.1
debugpy                                 1.8.9
decorator                               5.1.1
deepmerge                               2.0
defusedxml                              0.7.1
Deprecated                              1.2.15
deprecation                             2.1.0
dgl                                     2.1.0
dill                                    0.3.8
dimod                                   0.12.17
dirtyjson                               1.0.8
diskcache                               5.6.3
distlib                                 0.3.9

## Page 60

distlib                                 0.3.9
distributed                             2024.7.1
distributed-ucxx-cu12                   0.39.1
distro                                  1.9.0
dm-tree                                 0.1.8
docker                                  7.1.0
docutils                                0.21.2
DoubleML                                0.9.0
dropstackframe                          0.1.1
dtreeviz                                2.2.2
dtw-python                              1.5.3
dwave-cloud-client                      0.13.1
dwave-drivers                           0.4.4
dwave-gate                              0.3.2
dwave-greedy                            0.3.0
dwave-hybrid                            0.6.12
dwave-inspector                         0.5.1
dwave-inspectorapp                      0.3.3
dwave-neal                              0.6.0
dwave_networkx                          0.8.15
dwave-ocean-sdk                         8.0.1
dwave-optimization                      0.3.0
dwave-preprocessing                     0.6.6
dwave-samplers                          1.3.0
dwave-system                            1.26.0
dwave-tabu                              0.5.0
dwavebinarycsp                          0.3.0
ecos                                    2.0.14
einops                                  0.8.0
einx                                    0.3.0
EMD-signal                              1.6.4
empyrical-reloaded                      0.5.11
en-core-web-md                          3.7.1
en-core-web-sm                          3.7.1
et_xmlfile                              2.0.0
etuples                                 0.3.9
evaluate                                0.4.3
exchange_calendars                      4.6
executing                               2.1.0
faiss-cpu                               1.9.0.post1
Farama-Notifications                    0.0.4
fastai                                  2.7.18
fastai2                                 0.0.30
fastcore                                1.7.26
fastdownload                            0.0.7
fasteners                               0.19
fastjsonschema                          2.21.1
fastparquet                             2024.11.0
fastprogress                            1.0.3
fastrlock                               0.8.2
fasttext                                0.9.3
feature-engine                          1.6.2
featuretools                            1.31.0
filelock                                3.16.1
filetype                                1.2.0
findiff                                 0.10.2
FixedEffectModel                        0.0.5
FlagEmbedding                           1.2.11
Flask                                   3.1.0
flatbuffers                             24.3.25
fonttools                               4.55.2
formulaic                               1.0.2
fqdn                                    1.5.1
frozendict                              2.4.2
frozenlist                              1.5.0
fs                                      2.4.16
fsspec                                  2024.6.1
fugue                                   0.9.1
future                                  1.0.0
fuzzy-c-means                           1.7.2
gast                                    0.6.0
gatspy                                  0.3
gdown                                   5.2.0
gensim                                  4.3.3

## Page 61

gensim                                  4.3.3
geopandas                               1.0.1
gevent                                  24.11.1
gitdb                                   4.0.11
GitPython                               3.1.43
gluonts                                 0.16.0
google-ai-generativelanguage            0.6.10
google-api-core                         2.24.0
google-api-python-client                2.154.0
google-auth                             2.36.0
google-auth-httplib2                    0.2.0
google-generativeai                     0.8.3
google-pasta                            0.2.0
googleapis-common-protos                1.66.0
gpflow                                  2.9.2
gplearn                                 0.4.2
gpytorch                                1.13
graphene                                3.4.3
graphql-core                            3.2.5
graphql-relay                           3.2.0
graphviz                                0.20.3
greenlet                                3.1.1
grpcio                                  1.68.1
grpcio-status                           1.68.1
gunicorn                                23.0.0
gym                                     0.26.2
gym-notices                             0.0.8
gymnasium                               1.0.0
h11                                     0.14.0
h2o                                     3.46.0.6
h5netcdf                                1.4.1
h5py                                    3.12.1
hmmlearn                                0.3.3
holidays                                0.62
holoviews                               1.20.0
homebase                                1.0.1
hopcroftkarp                            1.2.5
html5lib                                1.1
httpcore                                1.0.7
httplib2                                0.22.0
httpstan                                4.13.0
httpx                                   0.28.1
huggingface-hub                         0.26.5
hurst                                   0.0.5
hvplot                                  0.11.1
hyperopt                                0.2.7
ibm-cloud-sdk-core                      3.22.0
ibm-platform-services                   0.59.0
idna                                    3.7
iisignature                             0.24
ijson                                   3.3.0
imageio                                 2.36.1
imbalanced-learn                        0.12.4
immutabledict                           4.2.1
importlib_metadata                      8.5.0
importlib_resources                     6.4.5
iniconfig                               2.0.0
injector                                0.22.0
interface-meta                          1.3.0
interpret                               0.6.7
interpret-core                          0.6.7
ipykernel                               6.29.5
ipympl                                  0.9.4
ipython                                 8.30.0
ipython-genutils                        0.2.0
ipywidgets                              8.1.5
isoduration                             20.11.0
itsdangerous                            2.2.0
jax                                     0.4.35
jaxlib                                  0.4.35
jaxtyping                               0.2.19
jedi                                    0.19.2
Jinja2                                  3.1.4

## Page 62

Jinja2                                  3.1.4
jiter                                   0.8.2
jmespath                                1.0.1
joblib                                  1.3.2
json5                                   0.10.0
jsonpatch                               1.33
jsonpath-ng                             1.7.0
jsonpointer                             2.1
jsonschema                              4.21.1
jsonschema-specifications               2024.10.1
jupyter                                 1.1.1
jupyter_ai                              2.28.2
jupyter_ai_magics                       2.28.3
jupyter_bokeh                           4.0.5
jupyter_client                          8.6.3
jupyter-console                         6.6.3
jupyter_core                            5.7.2
jupyter-events                          0.10.0
jupyter-lsp                             2.2.5
jupyter-resource-usage                  1.1.0
jupyter_server                          2.14.2
jupyter_server_proxy                    4.4.0
jupyter_server_terminals                0.5.3
jupyterlab                              4.3.2
jupyterlab_pygments                     0.3.0
jupyterlab_server                       2.27.3
jupyterlab_widgets                      3.0.13
kagglehub                               0.3.4
kaleido                                 0.2.1
keras                                   3.7.0
keras-hub                               0.18.1
keras-nlp                               0.18.1
keras-rl                                0.4.2
keras-tcn                               3.5.0
keras-tuner                             1.4.7
kiwisolver                              1.4.7
kmapper                                 2.1.0
korean-lunar-calendar                   0.3.1
kt-legacy                               1.0.5
langchain                               0.2.17
langchain-community                     0.2.19
langchain-core                          0.2.43
langchain-text-splitters                0.2.4
langcodes                               3.5.0
langsmith                               0.1.147
language_data                           1.3.0
lark                                    1.2.2
lazy_loader                             0.4
lazypredict                             0.2.14a1
libclang                                18.1.1
libmambapy                              1.5.8
libucx-cu12                             1.15.0.post2
lifelines                               0.30.0
lightgbm                                4.5.0
lightning                               2.4.0
lightning-utilities                     0.11.9
lime                                    0.2.0.1
line_profiler                           4.2.0
linear-operator                         0.5.3
linkify-it-py                           2.0.3
livelossplot                            0.5.5
llama-cloud                             0.1.6
llama-index                             0.12.2
llama-index-agent-openai                0.4.0
llama-index-cli                         0.4.0
llama-index-core                        0.12.5
llama-index-embeddings-openai           0.3.1
llama-index-indices-managed-llama-cloud 0.6.3
llama-index-legacy                      0.9.48.post4
llama-index-llms-openai                 0.3.3
llama-index-multi-modal-llms-openai     0.3.0
llama-index-program-openai              0.3.1
llama-index-question-gen-openai         0.3.0
llama-index-readers-file                0.4.1

## Page 63

llama-index-readers-file                0.4.1
llama-index-readers-llama-parse         0.4.0
llama-parse                             0.5.17
llvmlite                                0.42.0
locket                                  1.0.0
logical-unification                     0.4.6
loguru                                  0.7.3
lxml                                    5.3.0
lz4                                     4.3.3
Mako                                    1.3.8
mamba-ssm                               2.2.4
MAPIE                                   0.9.1
marisa-trie                             1.2.1
Markdown                                3.7
markdown-it-py                          3.0.0
MarkupSafe                              3.0.2
marshmallow                             3.23.1
matplotlib                              3.7.5
matplotlib-inline                       0.1.7
mdit-py-plugins                         0.4.2
mdurl                                   0.1.2
memray                                  1.15.0
menuinst                                2.1.2
mgarch                                  0.3.0
miniKanren                              1.0.3
minorminer                              0.2.15
mistune                                 3.0.2
ml-dtypes                               0.4.1
mlflow                                  2.18.0
mlflow-skinny                           2.18.0
mlforecast                              0.13.4
mljar-scikit-plot                       0.3.12
mljar-supervised                        1.1.9
mlxtend                                 0.23.3
mmh3                                    2.5.1
model-index                             0.1.11
modin                                   0.26.1
mplfinance                              0.12.10b0
mpmath                                  1.3.0
msgpack                                 1.1.0
multidict                               6.1.0
multipledispatch                        1.0.0
multiprocess                            0.70.16
multitasking                            0.0.11
murmurhash                              1.0.11
mypy-extensions                         1.0.0
namex                                   0.0.8
narwhals                                1.17.0
nbclient                                0.10.1
nbconvert                               7.16.4
nbformat                                5.10.4
ndindex                                 1.9.2
nest-asyncio                            1.6.0
networkx                                3.4.2
neural-tangents                         0.6.5
neuralprophet                           0.9.0
nfoursid                                1.0.1
ngboost                                 0.5.1
ninja                                   1.11.1.2
nixtla                                  0.6.4
nlpaug                                  1.1.11
nltk                                    3.8.1
nolds                                   0.6.1
nose                                    1.3.7
notebook                                7.3.1
notebook_shim                           0.2.4
numba                                   0.59.1
numerapi                                2.19.1
numexpr                                 2.10.2
numpy                                   1.26.4
nvidia-cublas-cu12                      12.4.5.8
nvidia-cuda-cupti-cu12                  12.4.127
nvidia-cuda-nvrtc-cu12                  12.4.127
nvidia-cuda-runtime-cu12                12.4.127

## Page 64

nvidia-cuda-runtime-cu12                12.4.127
nvidia-cudnn-cu12                       9.1.0.70
nvidia-cufft-cu12                       11.2.1.3
nvidia-curand-cu12                      10.3.5.147
nvidia-cusolver-cu12                    11.6.1.9
nvidia-cusparse-cu12                    12.3.1.170
nvidia-ml-py3                           7.352.0
nvidia-nccl-cu12                        2.21.5
nvidia-nvjitlink-cu12                   12.4.127
nvidia-nvtx-cu12                        12.4.127
nvtx                                    0.2.10
nx-cugraph-cu12                         24.8.0
oauthlib                                3.2.2
omegaconf                               2.2.3
openai                                  1.57.0
opencensus                              0.11.4
opencensus-context                      0.1.3
opencv-contrib-python-headless          4.10.0.84
opencv-python                           4.10.0.84
opendatalab                             0.0.10
openmim                                 0.3.9
openpyxl                                3.1.5
opentelemetry-api                       1.28.2
opentelemetry-sdk                       1.28.2
opentelemetry-semantic-conventions      0.49b2
openxlab                                0.0.11
opt_einsum                              3.4.0
optree                                  0.13.1
optuna                                  4.1.0
ordered-set                             4.1.0
orjson                                  3.10.12
ortools                                 9.9.3963
osqp                                    0.6.7.post3
overrides                               7.7.0
packaging                               24.1
pandas                                  2.1.4
pandas-flavor                           0.6.0
pandas_market_calendars                 4.4.2
pandas_ta                               0.3.14b0
pandocfilters                           1.5.1
panel                                   1.5.4
param                                   2.1.1
parso                                   0.8.4
partd                                   1.4.2
pastel                                  0.2.1
pathos                                  0.3.2
patsy                                   1.0.1
pbr                                     6.1.0
pdf2image                               1.17.0
peewee                                  3.17.3
peft                                    0.13.2
penaltymodel                            1.1.0
PennyLane                               0.39.0
PennyLane_Lightning                     0.39.0
PennyLane-qiskit                        0.36.0
persim                                  0.3.7
pexpect                                 4.9.0
pgmpy                                   0.1.26
pillow                                  10.4.0
pingouin                                0.5.5
pip                                     24.0
platformdirs                            3.10.0
plotly                                  5.24.1
plotly-resampler                        0.10.0
plucky                                  0.4.3
pluggy                                  1.5.0
ply                                     3.11
pmdarima                                2.0.4
polars                                  1.16.0
pomegranate                             1.1.1
POT                                     0.9.5
pox                                     0.3.5
ppft                                    1.7.6.9

## Page 65

ppft                                    1.7.6.9
pprofile                                2.2.0
preshed                                 3.0.9
prometheus_client                       0.21.1
prompt_toolkit                          3.0.48
propcache                               0.2.1
prophet                                 1.1.6
proto-plus                              1.25.0
protobuf                                5.29.1
psutil                                  5.9.8
ptyprocess                              0.7.0
PuLP                                    2.9.0
pure_eval                               0.2.3
py-cpuinfo                              9.0.0
py-heat                                 0.0.6
py-heat-magic                           0.0.2
py_lets_be_rational                     1.0.1
py-spy                                  0.4.0
py_vollib                               1.0.1
py4j                                    0.10.9.7
pyaml                                   24.9.0
pyarrow                                 16.1.0
pyasn1                                  0.6.1
pyasn1_modules                          0.4.1
pybind11                                2.13.6
pycaret                                 3.3.2
pycosat                                 0.6.6
pycparser                               2.21
pycryptodome                            3.21.0
pyct                                    0.5.0
pydantic                                2.9.2
pydantic_core                           2.23.4
PyDMD                                   2024.12.1
pyerfa                                  2.0.1.5
pyfolio-reloaded                        0.9.8
Pygments                                2.18.0
PyJWT                                   2.10.1
pykalman                                0.9.7
pylev                                   1.4.0
pylibcugraph-cu12                       24.8.0
pylibraft-cu12                          24.8.1
pyluach                                 2.2.0
pymannkendall                           1.4.3
pymc                                    5.19.0
pymdptoolbox                            4.0b3
pynndescent                             0.5.13
pynvjitlink-cu12                        0.4.0
pynvml                                  11.4.1
pyod                                    2.0.2
pyogrio                                 0.10.0
Pyomo                                   6.8.2
pyparsing                               3.2.0
pypdf                                   5.1.0
pyportfolioopt                          1.5.6
pyproj                                  3.7.0
PyQt6                                   6.7.1
PyQt6-Qt6                               6.7.3
PyQt6_sip                               13.9.0
pyrb                                    1.0.1
pyre-extensions                         0.0.32
pyro-api                                0.1.2
pyro-ppl                                1.9.1
pysimdjson                              6.0.2
PySocks                                 1.7.1
pyspnego                                0.11.2
pystan                                  3.10.0
pytensor                                2.26.4
pytesseract                             0.3.10
pytest                                  8.3.4
pytest-runner                           6.0.1
python-dateutil                         2.9.0.post0
python-json-logger                      2.0.7
python-statemachine                     2.5.0
pytorch-forecasting                     1.2.0

## Page 66

pytorch-forecasting                     1.2.0
pytorch-ignite                          0.5.1
pytorch-lightning                       2.4.0
pytorch-metric-learning                 2.3.0
pytorch-tabnet                          4.1.0
pytz                                    2024.2
pyvinecopulib                           0.6.5
pyviz_comms                             3.0.3
PyWavelets                              1.7.0
PyYAML                                  6.0.2
pyzmq                                   26.2.0
qdldl                                   0.1.7.post4
qiskit                                  1.2.4
qiskit-aer                              0.15.1
qiskit-ibm-provider                     0.11.0
qiskit-ibm-runtime                      0.34.0
quadprog                                0.1.13
quantecon                               0.7.2
QuantLib                                1.36
QuantStats                              0.0.64
raft-dask-cu12                          24.8.1
rapids-dask-dependency                  24.8.0
rauth                                   0.7.3
ray                                     2.39.0
Rbeast                                  0.1.23
referencing                             0.35.1
regex                                   2024.11.6
requests                                2.32.3
requests_ntlm                           1.3.0
requests-oauthlib                       1.3.1
requests-toolbelt                       1.0.0
rfc3339-validator                       0.1.4
rfc3986-validator                       0.1.1
rich                                    13.9.4
ripser                                  0.6.10
Riskfolio-Lib                           6.1.1
riskparityportfolio                     0.6.0
river                                   0.21.0
rmm-cu12                                24.8.2
rpds-py                                 0.22.3
rsa                                     4.9
ruamel.yaml                             0.18.6
ruamel.yaml.clib                        0.2.8
ruptures                                1.1.9
rustworkx                               0.15.1
s3transfer                              0.10.4
safetensors                             0.4.5
SALib                                   1.5.1
schemdraw                               0.15
scikeras                                0.13.0
scikit-base                             0.7.8
scikit-image                            0.22.0
scikit-learn                            1.4.2
scikit-learn-extra                      0.3.0
scikit-optimize                         0.10.2
scikit-plot                             0.3.7
scikit-tda                              1.1.1
scipy                                   1.11.4
scs                                     3.2.7
sdeint                                  0.3.0
seaborn                                 0.13.2
Send2Trash                              1.8.3
sentence-transformers                   3.3.1
sentencepiece                           0.2.0
seqeval                                 1.2.2
setuptools                              65.5.0
setuptools-scm                          8.1.0
shap                                    0.46.0
shapely                                 2.0.6
Shimmy                                  2.0.0
simpervisor                             1.0.0
simplejson                              3.19.3
simpy                                   4.1.1
six                                     1.17.0

## Page 67

six                                     1.17.0
sklearn-json                            0.1.0
sktime                                  0.26.0
slicer                                  0.0.8
smart-open                              7.0.5
smmap                                   5.0.1
sniffio                                 1.3.1
sortedcontainers                        2.4.0
soupsieve                               2.6
spacy                                   3.7.5
spacy-legacy                            3.0.12
spacy-loggers                           1.0.5
SQLAlchemy                              2.0.36
sqlparse                                0.5.3
srsly                                   2.5.0
ssm                                     0.0.1
stable_baselines3                       2.4.0
stack-data                              0.6.3
stanio                                  0.5.1
statsforecast                           1.7.8
statsmodels                             0.14.4
stevedore                               5.4.0
stochastic                              0.6.0
stockstats                              0.6.2
stopit                                  1.1.2
striprtf                                0.0.26
stumpy                                  1.13.0
symengine                               0.13.0
sympy                                   1.13.1
ta                                      0.11.0
ta-lib                                  0.5.1
tables                                  3.10.1
tabulate                                0.8.10
tadasets                                0.2.1
tbats                                   1.1.3
tblib                                   3.0.0
tenacity                                8.5.0
tensorboard                             2.18.0
tensorboard-data-server                 0.7.2
tensorboardX                            2.6.2.2
tensorflow                              2.18.0
tensorflow-addons                       0.23.0
tensorflow_decision_forests             1.11.0
tensorflow-io-gcs-filesystem            0.37.1
tensorflow-probability                  0.25.0
tensorflow-text                         2.18.0
tensorly                                0.9.0
tensorrt                                10.7.0
tensorrt_cu12                           10.7.0
tensorrt-cu12-bindings                  10.7.0
tensorrt-cu12-libs                      10.7.0
tensortrade                             1.0.3
termcolor                               2.5.0
terminado                               0.18.1
text-unidecode                          1.3
textual                                 1.0.0
tf_keras                                2.18.0
tf2jax                                  0.3.6
thinc                                   8.2.5
threadpoolctl                           3.5.0
thundergbm                              0.3.17
tifffile                                2024.9.20
tigramite                               5.2.6.7
tiktoken                                0.8.0
timm                                    1.0.3
tinycss2                                1.4.0
tinygrad                                0.10.0
tokenizers                              0.20.3
toml                                    0.10.2
toolz                                   0.12.1
torch                                   2.5.1
torch_cluster                           1.6.3
torch-geometric                         2.6.1

## Page 68

torch-geometric                         2.6.1
torch_scatter                           2.1.2
torch_sparse                            0.6.18
torch_spline_conv                       1.2.2
torchdata                               0.10.0
torchmetrics                            1.2.1
torchvision                             0.20.1
tornado                                 6.4.2
TPOT                                    0.12.2
tqdm                                    4.66.5
traitlets                               5.14.3
transformers                            4.46.3
treelite                                4.3.0
triad                                   0.9.8
triton                                  3.1.0
truststore                              0.8.0
tsdownsample                            0.1.3
tsfel                                   0.1.9
tsfresh                                 0.20.2
tslearn                                 0.6.3
tweepy                                  4.14.0
typeguard                               2.13.3
typer                                   0.9.4
typer-config                            1.4.2
types-python-dateutil                   2.9.0.20241206
typing_extensions                       4.12.2
typing-inspect                          0.9.0
tzdata                                  2024.2
uc-micro-py                             1.0.3
ucx-py-cu12                             0.39.2
ucxx-cu12                               0.39.1
umap-learn                              0.5.7
update-checker                          0.18.0
uri-template                            1.3.0
uritemplate                             4.1.1
urllib3                                 2.2.3
utilsforecast                           0.2.4
virtualenv                              20.28.0
wasabi                                  1.1.3
wcwidth                                 0.2.13
weasel                                  0.4.1
webargs                                 8.6.0
webcolors                               24.11.1
webencodings                            0.5.1
websocket-client                        1.8.0
websockets                              14.1
Werkzeug                                3.1.3
wheel                                   0.44.0
widgetsnbextension                      4.0.13
window_ops                              0.0.15
woodwork                                0.31.0
wordcloud                               1.9.4
wrapt                                   1.16.0
wurlitzer                               3.1.1
x-transformers                          1.42.24
xarray                                  2024.11.0
xarray-einstats                         0.8.0
xgboost                                 2.1.3
xlrd                                    2.0.1
XlsxWriter                              3.2.0
xxhash                                  3.5.0
xyzservices                             2024.9.0
yarl                                    1.18.3
ydf                                     0.9.0
yellowbrick                             1.5
yfinance                                0.2.50
zict                                    3.0.0
zipp                                    3.21.0
zope.event                              5.0
zope.interface                          7.2
zstandard                               0.23.0

## Page 69

Request New Libraries
To request a new library,
contact us
. We will add the library to the queue for review and deployment. Since the
libraries run on our servers, we need to ensure they are secure and won't cause harm. The process of adding new
libraries takes 2-4 weeks to complete. View the list of libraries currently under review on the
Issues list of the Lean
GitHub repository
.


## Page 70

Development Environment > Working With VS Code
Development Environment
Working With VS Code
Introduction
The VS Code Integrated Development Environment (IDE) lets you work on research notebooks and develop
algorithms for backtesting and live trading. When you
open a project
, the IDE automatically displays.

You can
access your trading algorithms from anywhere in the world with just an internet connection and a browser.

Supported Languages
The Lean engine supports C# and Python.

Python is less verbose, has more third-party libraries, and is more
popular among the QuantConnect community than C#. C# is faster than Python and it's easier to contribute to Lean
if you have features written in C# modules. Python is also the native language for the research notebooks, so it's
easier to use in the Research Environment.

The programming language that you have set on your account determines how autocomplete and IntelliSense are
verified and determines the types of files that are included in your new projects. If you have Python set as your
programming language, new projects will have
.py
files. If you have C# set as your programming language, new
projects will have
.cs
files.

Change Languages
To change the default programming language for your new projects, adjust the
User: Preferred Language
extension setting
.

Console
The console panel at the bottom of the IDE provides some helpful information while you're developing algorithms.

Problems
The
Problems
tab of the panel highlights the coding errors in your algorithms.

Terminal
The
Terminal
tab of the panel serves as a command line interface in the directory of your project.

Ask Mia
The
Ask Mia
tab of the panel is where you can interact with our AI assistant, Mia.


## Page 71

Mia provides contextual assistance to most issues you may encounter when developing a strategy, including build
errors, API methods, and best coding practices. It has been trained on hundreds of algorithms and thousands of
documentation pages.

To clear the chat with Mia, click the
Clear Mia Chat
icon in the top-right corner of the panel.

Navigate the File Outline
The
Outline
section in the Explorer panel is an easy way to navigate your files. The section shows the name of
classes, members, and functions defined throughout the file. Click one of the names to jump your cursor to the
respective definition in the file. To view the
Outline
,
open a project
and then, in the left navigation menu, click the
Explorer
icon.

Split the Editor
The editor can split horizontally and vertically to display multiple files at once. Follow these steps to split the editor:

1
.

Open a project
.

2
.

In the left navigation bar, click the
Explorer
icon.

3
.

In the
QC (Workspace)
section, drag and drop the files you want to open.


## Page 72

Show and Hide Code Blocks
The editor can hide and show code blocks to make navigating files easier. To hide and show code blocks,
open a
project
and then click the
arrow
icon next to a line number.

Keyboard Shortcuts
Keyboard shortcuts are combinations of keys that you can issue to manipulate the IDE. They can speed up your
workflow because they remove the need for you to reach for your mouse.

Follow these steps to view the keyboard shortcuts of your account:

1
.

Open a project
.

2
.

Press
F1
.

3
.

Enter "Preferences: Open Keyboard Shortcuts".

4
.

Click
Preferences: Open Keyboard Shortcuts
.

To set a key binding for a command, click the
pencil
icon in the left column of the keyboard shortcuts table, enter
the key combination, and then press
Enter
.


## Page 73

Private Cloud
Private Cloud
Introduction
The Private Cloud add-on to the Local Platform enables a cluster of centrally managed servers to run work tasks
from a distributed team of users. This is much more efficient than each quant having a full copy of data or their
own GPU resources on their individual computers.

Key Features
Share access to centralized servers with expensive specialized hardware. Set up a powerful server with
plenty of RAM, CPU, and GPU resources for your team to build and train the latest models.

Provide distributed teams with safe, monitored access to proprietary data. Centralizing data allows your team
to access it without the potential for distribution.

Keep infrastructure costs low by reducing total hardware expenses and making better use of hardware.

Requirements
To use a Private Cloud, you need an Institutional Subscription to the Local Platform with the Private-Cloud Add-On.

This is licensed per server and supports scaling up to 10 servers. If you're interested in this solution,
make an
appointment
with our team to discuss if it will work for your fund.

For full pricing information, see the
Pricing
page.

Infrastructure Layout
The following image describes the Private cloud infrastructure:


## Page 74

Clients run research notebooks, backtests, optimizations, or live trading strategies on their laptops using the
QuantConnect extension in VSCode.

The work runs on the centralized servers utilizing the centralized data and
powerful servers inside the corporate local network.

Results are streamed back to the Local Platform user interface
so the quant can research as before.

Deploy a Private Cloud
To deploy a private cloud, follow these steps:

Set up a Master Work Server
Set up a Master Work Server
1
.

Install and authenticate the LEAN CLI
.

2
.

Run the
lean private-cloud start
LEAN CLI command to start a work queue and listen for jobs from the
team.

$ lean private-cloud start --master --stop --master-domain {example.master.domain} --compute="
[{\"count\":3,\"type\":\"both\"}]" --token {token}
If you are setting up a single server, this is all you need to do.

If you don't provide the
--token
, LEAN CLI generates one. If you don't define the
--compute
, LEAN CLI
prompts for configuration options. The
--stop
optional argument stops any previous deployment (see
lean
private-cloud stop
).

3
.

To expand the private cluster further so work is distributed across many servers, install the LEAN CLI into the
second server and run
lean deploy private-cloud --slave
.


## Page 75

$ lean private-cloud start --slave --master-domain {example.master.domain} --slave-domain
{example.slave.domain} --compute="[{\"count\":2,\"type\":\"both\"}]" --token {token}
This will spin up the second work-server to consume jobs.

Set up a Team Thin-Client
Set up a Team Thin-Client
1
.

On the quant analyst's computer,
install the Local Platform
.

2
.

Install and authenticate the LEAN CLI
.

3
.

Open a QuantConnect project
inside the VSCode extension and select the
Private Cloud
deployment target
.

4
.

Enter the IP/DNS of the master-work server provided when running the LEAN CLI start-up command.


## Page 76

Projects
Projects
Projects > Getting Started
Projects
Getting Started
Introduction
Projects contain files to run backtests, launch research notebooks, perform parameter optimizations, and deploy
live trading strategies. You need to create projects in order to create strategies and share your work with other
members. Projects enable you to generate institutional-grade reports on the performance of your backtests. You
can create your projects from scratch or you can utilize pre-built libraries and third-party packages to expedite
your development process.

View All Projects
To view all your projects, open the
organization workspace
directory on your local machine.

Create Projects
Follow these steps to create a project on Local Platform:

1
.

Log in to Local Platform
.

2
.

In the left navigation menu, click the
QuantConnect
icon.

3
.

If a project is already open,
close it
.

4
.

In the Open Project panel, click
Create Project
.

5
.

Enter the project name and then press
Enter
.

The new project directory is added to your
organization workspace
directory and the project opens.

Open Projects
Follow these steps to open a project on Local Platform:


## Page 77

1
.

Log in to Local Platform
.

2
.

In the left navigation menu, click the
QuantConnect
icon.

3
.

If a project is already open,
close it
.

4
.

In the Project panel, click
Open Project
.

5
.

In the Open QuantConnect Project window, click a project in your organization workspace and then click
Select
.

6
.

If an
I Trust the Authors
button appears, click it.

Close Projects
Follow these steps to close a project:

1
.

In the left navigation menu, click the
QuantConnect
icon.

2
.

In the Project panel, click
Close
.

Clone Projects
Clone a project to create a new copy of the project and save it within the same organization. When you clone a
project, the project files are duplicated but the backtest results and live deployment history are not retained.

Cloning enables you to test small changes in your projects before merging the changes back into the original
project and start a new live deployment record.

Follow these steps to clone a project:


## Page 78

1
.

Open the project
.

2
.

In the left navigation menu, click the
QuantConnect
icon.

3
.

In the Project panel, click
Clone
.

The cloned version of the project opens in a new VS Code window.

Rename Projects
Follow these steps to rename a project:

1
.

Open the project
.

2
.

In the left navigation menu, click the
QuantConnect
icon.

3
.

In the Project panel, hover over the project name and then click the
pencil
icon that appears.

4
.

In the
Name
field, enter the new project name and then click
Save Changes
.

The project name must only contain
-
,
_
, letters, numbers, and spaces. The project name can't start with a space
or be any of the following reserved names: CON, PRN, AUX, NUL, COM1, COM2, COM3, COM4, COM5, COM6,
COM7, COM8, COM9, LPT1, LPT2, LPT3, LPT4, LPT5, LPT6, LPT7, LPT8, or LPT9.

Create Project Directories
Set the name of a project to
directoryName
/
projectName
to create a project directory.

Set Descriptions
You can give a project a description to provide a high-level overview of the project and its functionality.

Descriptions make it easier to return to old projects and understand what is going on at a high level without having
to look at the code. The project description is also displayed at the top of backtest reports, which you can create
after your backtest completes.

Follow these steps to set the project description:

1
.

Open the project
.

2
.

In the Project panel, hover over the project name and then click the
pencil
icon that appears.


## Page 79

3
.

In the
Description
field, enter the new project description and then click
Save Changes
.

Edit Parameters
Algorithm parameters are hard-coded values for variables in your project that are set outside of the code files. Add
parameters to your projects to remove hard-coded values from your code files and to perform parameter
optimizations. You can add parameters, set default parameter values, and remove parameters from your projects.

Add Parameters
Follow these steps to add an algorithm parameter to a project:

1
.

Open the project
.

2
.

In the left navigation menu, click the
QuantConnect
icon.

3
.

In the Project panel, click
Add New Parameter
.

4
.

Enter the parameter name.

The parameter name must be unique in the project.

5
.

Enter the default value.

6
.

Click
Create Parameter
.

To get the parameter values into your algorithm, see
Get Parameters
.

Set Default Parameter Values
Follow these steps to set the default value of an algorithm parameter in a project:

1
.

Open the project
.

2
.

In the left navigation menu, click the
QuantConnect
icon.

3
.

In the Project panel, hover over the algorithm parameter and then click the
pencil
icon that appears.

4
.

Enter a default value for the parameter and then click
Save
.

The Project panel displays the default parameter value next to the parameter name.

Delete Parameters
Follow these steps to delete an algorithm parameter in a project:


## Page 80

1
.

Open the project
.

2
.

In the left navigation menu, click the
QuantConnect
icon.

3
.

In the Project panel, hover over the algorithm parameter and then click the
trash can
icon that appears.

4
.

Remove the
GetParameter
calls that were associated with the parameter from your code files.

Delete Projects
Follow these steps to delete a project:

1
.

Open the project
.

2
.

In the left navigation menu, click the
QuantConnect
icon.

3
.

In the Project panel, click
Delete
.

Encrypt Projects
When you save projects in QuantConnect Cloud, you can save encrypted versions of your project files instead of
the raw, human readable, file content.

Encrypting your projects gives you an additional layer of protection.

To use
the encryption system, you provide your own encryption key, which your local browser saves to memory.

For
more information about project encryption, see
Encryption
.

Get Project Id
To get the project Id, open the
<organizationWorkspace>
/ <projectName> / config.json
file and look for the value
of the
local-id
or
cloud-id
key. An example project Id is 13946911.


## Page 81

Projects > Files
Projects
Files
Introduction
The files in your projects enable you to implement trading algorithms, perform research, and store important
information. Python projects start with a
main.py
and a
research.ipynb
file. C# projects start with a
Main.cs
and a
Research.ipynb
file. Use the
main.py
or
Main.cs
file to implement trading algorithms and use the
ipynb
file to
access the Research Environment.

Supported File Types
The Local Platform supports the following file types:

.cs
.ipynb
.py
.html
.css
Code Files
The
.py
/
.cs
files are code files. These are the files where you implement your trading algorithm. When you
backtest the project or deploy the project to live trading, the LEAN engine executes the algorithm you define in
these code files.

Notebook Files
The
.ipynb
files are notebook files. These are the files you open when you want to access the
Research
Environment
to perform quantitative research.

Custom Report Files
The
.html
/
.css
files are for creating custom
reports
.

Configuration Files
Projects also contain configuration files, which are
.json
files, but they aren't displayed in the Explorer panel. These
files contain information like the project description, parameters, and shared libraries. For more information about
project configuration files, see
Configuration
.

Result Files
When you run a backtest, optimize some parameters, or deploy a strategy to live trading on your local machine, the
results are saved as phyical files in the project directory. Local Platform doesn't push these result files to

## Page 82

QuantConnect Cloud.

View Files
To view the files in a project,
open the project
and then, in the left navigation bar, click the
Explorer
icon.

The
QC (Workspace)
section of the Explorer panel shows the files in the project.

Add Files
Follow these steps to add a file to a project:

1
.

Open the project
.

2
.

In the left navigation menu, click the
Explorer
icon.

3
.

In the Explorer panel, expand the
QC (Workspace)
section.

4
.

Click the
New File
icon.

5
.

Enter a file name and extension.

6
.

Press
Enter
.

Add Directories
You can organize the code and notebook files in your project into directories to make navigating them easier. For
example, if you have multiple
Alpha models
in your strategy, you can create an
alphas
directory in your project to
hold a file for each Alpha model.

Follow these steps to add a directory to a project:

1
.

Open the project
.

2
.

In the left navigation menu, click the
Explorer
icon.

3
.

In the Explorer panel, expand the
QC (Workspace)
section.

4
.

Click the
New Directory
icon.

5
.

Enter a directory name and then press
Enter
.


## Page 83

The following directory names are reserved:

.ipynb_checkpoints
,
.idea
,
.vscode
,
__pycache__
,
bin
,
obj
,
backtests
,
live
,
optimizations
,
storage
, and
report
.

Open Files
Follow these steps to open a file in a project:

1
.

Open the project
.

2
.

In the left navigation menu, click the
Explorer
icon.

3
.

In the Explorer panel, click the file you want to open.

Close Files
To close a file, at the top of VS Code, click the
x
button on the file tab you want to close.

To close all of the files in a project, at the top of VS Code, right-click one of the file tabs and then click
Close All
.

Rename Files and Directories
Follow these steps to rename a file or directory in a project:

1
.

Open the project
.

2
.

In the left navigation menu, click the
Explorer
icon.

3
.

In the Explorer panel, right-click the file or directory you want to rename and then click
Rename
.

4
.

Enter the new name and then press
Enter
.

The following directory names are reserved:

.ipynb_checkpoints
,
.idea
,
.vscode
,
__pycache__
,
bin
,
obj
,
backtests
,
live
,
optimizations
,
storage
, and
report
.

Delete Files and Directories
Follow these steps to delete a file or directory in a project:

1
.

Open the project
.


## Page 84

2
.

In the left navigation menu, click the
Explorer
icon.

3
.

In the Explorer panel, right-click the file or directory you want to delete and then click
Delete Permanently
.

4
.

Click
Delete
.


## Page 85

Projects > Shared Libraries
Projects
Shared Libraries
Introduction
Project libraries are QuantConnect projects you can merge into your project to avoid duplicating code files. If you
have tools that you use across several projects, create a library.

Create Libraries
Follow these steps to create a library:

1
.

Open a project
.

2
.

In the left navigation menu, click the
QuantConnect
icon.

3
.

In the Project panel, click
Add Library
.

4
.

Click
Create New
.

5
.

In the
Input Library Name
field, enter a name for the library.

6
.

Click
Create Library
.

The template library files are added to a new project in the
Library
directory in your
organization workspace
.

7
.

In the left navigation menu, click the
Explorer
icon.

8
.

In Explorer panel, open the
Library.py
file and implement your library.

Add Libraries
Follow these steps to add a library to your project:

1
.

Open the project
.

2
.

In the left navigation menu, click the
QuantConnect
icon.

3
.

In the Project panel, click
Add Library
.

4
.

Click the
Choose a library...

field and then click a library from the drop-down menu.

5
.

Click
Add Library
(e.g.

Calculators
).

The library files are added to your project. To view the files, in the right navigation menu, click the
Explorer
icon.

6
.

Import the library into your project to use the library.

Rename Libraries
from Calculators.TaxesCalculator import TaxesCalculator
class AddLibraryAlgorithm(QCAlgorithm):

taxes_calculator = TaxesCalculator()
PY

## Page 86

To rename a library,
open the library project file
and then
rename the project
.

Remove Libraries
Follow these steps to remove a library from your project:

1
.

Open the project
that contains the library you want to remove.

2
.

In the left navigation menu, click the
QuantConnect
icon.

3
.

In the Project panel, hover over the library name and then click the
trash can
icon that appears.

The library files are removed from your project.

Delete Libraries
To delete a library,
delete the library project file
.


## Page 87

Projects > Version Control
Projects
Version Control
Introduction
Version control is the practice of tracking and managing changes to code files. By using version control, you can
save an extra back up of your project files in the cloud, keep a history of all code changes, and easily revert
changes to your projects.

Create Workspace Repositories
Follow these steps to set up a new version control repository for one of your
organization workspaces
:

1
.

In your version control system,
create a new repository
for the organization workspace.

2
.

Open a terminal in your organization workspace and then
clone
the new repository to a temporary directory.

$ git clone https://github.com/<userName>/<repoName>.git temp
3
.

Move the
.git
directory from the temporary directory to the workspace directory.

$ mv temp/.git <workspaceDirectory>/.git
4
.

Delete the temporary directory.

$ rm -r temp
Push Changes to Git
Follow these steps to push the changes of your organization workspace to your version control system:

1
.

Open a terminal in your organization workspace and then add the project directories and the
Library
.

$ git add Library/
$ git add <projectDirectory1>/
$ git add <projectDirectory2>/
2
.

Commit the changes.

$ git commit -am "Latest Updates"

## Page 88

3
.

Push the changes to the repository.

$ git push

## Page 89

Datasets
Datasets
Datasets > Getting Started
Datasets
Getting Started
Introduction
You need local data to run algorithms and perform research on Local Platform.

Download Formats
You can download individual data files or bulk download entire universes of assets. For more information about
each of these data formats, see
Downloading Data
.

Physical Location
When you download data from the Dataset Market, it's stored in the
data
directory in your
organization workspace
. This is the same directory that LEAN reads data from when you run an algorithm or spin up a research notebook.

To change the directory from which LEAN reads the data, open the
configuration file
and adjust the value under
the
data-folder
key. The data folder should be fast and spacious. Follow these steps to check the approximate
size of the datasets in the Dataset Market:

1
.

Open the
Download in Bulk
page.

2
.

Click a dataset.

3
.

Scroll down to the
Size and Format
section.

Data Formats
LEAN strives to use an open, human-readable format, so all data is stored in flat files (formatted as CSV or JSON).

The data is compressed on disk using zip. For more information about general data formats, see the
LEAN Data
Formats README
in the LEAN GitHub repository. The following README files explain the data formats of specific
asset classes:

Equity
Equity Options
Crypto
Forex
Futures
CFD

## Page 90

Live Trading
You need live data providers to inject data into your algorithm so that you can make real-time trading decisions and
so that the values of the securities in your portfolio are updated. The data providers you have available to you
depend on where you deploy the algorithm. When you
request historical data
in local algorithms, the historical data
comes from your dataset vendor. Familiarize yourself with the quotas and limits of your data provider to avoid
errors.

Local Deployments
When you deploy local algorithms, you can use any of the following data providers:

A brokerage data provider
These are streams of live security prices that come directly from your brokerage.

IQFeed
To view the asset classes that our IQFeed integration supports, see
Supported Assets
.

Polygon
To view the asset classes that our Polygon integration supports, see
Supported Assets
.

Cloud Deployments
When you deploy algorithms to QuantConnect Cloud, you can use any of
the data providers we support in the
cloud
. Your live algorithms run on our co-located servers that have 10 GB transfer speeds and low latency.


## Page 91

Datasets > Downloading Data
Datasets
Downloading Data
To locally run the LEAN engine, you need local data. If you have a Download license, you can store datasets on
your local machine. This download is for the licensed organization's internal LEAN use only and cannot be
redistributed or converted in any format. If you study the data and produce some charts, you may share images of
the charts online if the original data can't be to reconstructed from the image. The cost of the license depends on
the dataset and it's calculated on a per-file or per-day basis. If you bulk download datasets, you can download
historical data packages or daily updates. In most cases, you need both.

Download By Ticker
Low cost option for individual tickers
Download in Bulk
All tickers to avoid selection bias
See Also
Datasets

## Page 92

Datasets > Alpha Vantage
Datasets
Alpha Vantage
Introduction
Instead of using the data from QuantConnect or your brokerage, you can use Alpha Vantage for historical data.

This page explains our integration with their API and its functionality.

To use Alpha Vantage, you need to
get a free
or
premium API key
.

To view the implementation of the Alpha Vantage integration, see the
Lean.DataSource.AlphaVantage repository
.

Supported Datasets
The Alpha Vantage data provider serves asset price data directly from
Alpha Vantage's Time Series Stock Data
APIs
.

Our integration supports
US Equity
securities.

It only provides the raw price data, so
download the US Equity
Security Master with the CLI
to get adjusted prices.

Universe Selection
Universe selection
is available with the Alpha Vantage data provider if you download the data from the
Dataset
Market
.

The dataset listings show how to download the universe selection data with the CLI.

For live trading, you'll
need to periodically download the new data from QuantConnect Cloud, which you can automate with Python
scripts.

For example, the following tutorials explain how to download historical data and download daily updates:

US ETF Constituents
US Equity Coarse Universe
Alternative Data
If you have licensed alternative data with QuantConnect, it works as expected with the Alpha Vantage data
provider for research, backtesting, and live trading.

Research
To use Alpha Vantage data in the Research Environment on Local Platform, first
start the Research Environment
with the CLI
and
request the data you need
.

All the data you request will be cached in your hard drive, so you can
then
open the Research Environment with the Local Platform UX
and access it.

Backtesting
To run an on-premise backtest on Local Platform with Alpha Vantage data, first
backtest the algorithm on your
local machine with the CLI
.

All the data your backtest requests will be cached in your hard drive, so you can then
run the backtest on-premise with the Local Platform UX
and access it.

Optimization

## Page 93

To run an on-premise optimization on Local Platform with Alpha Vantage data, first
backtest the algorithm on your
local machine with the CLI
.

All the data your backtest requests will be cached in your hard drive, so you can then
run the optimization on-premise with the Local Platform UX
and access it.

Live Trading
The Alpha Vantage data provider is not currently supported for live trading on Local Platform.

Pricing
To view the prices of the Alpha Vantage API packages, see the
Premium API Key
page on the Alpha Vantage
website.


## Page 94

Datasets > Polygon
Datasets
Polygon
Introduction
Polygon was founded by Quinton Pike in 2017
with the goal to "break down the barriers that have traditionally
limited access to high-quality financial data for all". Polygon provides institutional-grade Equity, Option, Index,
Forex, and Crypto data for business and educational purposes.

The Polygon data provider serves asset prices from Polygon.

This page explains our integration with their API and
its functionality.

To view the implementation of the Polygon integration, see the
Lean.DataSource.Polygon repository
.

Supported Datasets
The Polygon data provider sources data directly from Polygon. Our integration supports securities from the
following asset classes:

US Equity
US Equity Options
US Indices
US Index Options
This data provider provides the raw price data, so
download the US Equity Security Master with the CLI
to get
adjusted Equity prices.

For more information about the data source, see the
Polygon API documentation
.

Universe Selection
In local deployments,
universe selection
is available with the Polygon data provider if you download the data from
the
Dataset Market
.

The dataset listings show how to download the universe selection data with the CLI.

For live
trading, you'll need to periodically download the new data from QuantConnect Cloud, which you can automate with
Python scripts.

For example, the following tutorials explain how to download historical data and download daily
updates:

US Equity Coarse Universe
US Equity Option Universe
US ETF Constituents
US Index Option Universe
In cloud deployments, QuantConnect Cloud provides the universe selection datasets.

Alternative Data

## Page 95

If you have licensed alternative data with QuantConnect, it works as expected with the Polygon data provider for
research, backtesting, and live trading.

Research
To use Polygon data in the Research Environment on Local Platform, first
start the Research Environment with the
CLI
and
request the data you need
.

All the data you request will be cached in your hard drive, so you can then
open the Research Environment with the Local Platform UX
and access it.

Backtesting
To run an on-premise backtest on Local Platform with Polygon data, first
backtest the algorithm on your local
machine with the CLI
.

All the data your backtest requests will be cached in your hard drive, so you can then
run
the backtest on-premise with the Local Platform UX
and access it.

Optimization
To run an on-premise optimization on Local Platform with Polygon data, first
backtest the algorithm on your local
machine with the CLI
.

All the data your backtest requests will be cached in your hard drive, so you can then
run
the optimization on-premise with the Local Platform UX
and access it.

Live Trading
The following sections explain live trading deployment and data updates when using the Polygon data provider.

Deployment
Follow these steps to deploy a live trading algorithm that uses the Polygon data provider:

1
.

Open the project
that you want to deploy.

2
.

Click the
/
Deploy Live
icon.

If you deploy to QuantConnect Cloud, you must have an available
live trading node
for each live trading
algorithm you deploy.

3
.

On the Deploy Live page, click the
Brokerage
field and then click your brokerage from the drop-down menu.

4
.

Enter the required brokerage authentication information.

For more information about the required information for each brokerage, see the
Deploy Live Algorithms
section of your
brokerage documentation
.

5
.

In the
Data Provider
section of the deployment wizard, click
Show
.

6
.

Click the
Data Provider 1
field and then click
Polygon
from the drop-down menu.

7
.

Enter your Polygon API Key.


## Page 96

8
.

Click
Save
.

9
.

(Optional)
If your brokerage supports exisiting
cash
and
position holdings
, add them.

10
.

(Optional)
If you are deploying to QuantConnect Cloud,
set up notifications
.

11
.

Configure the
Automatically restart algorithm
setting.

By enabling
automatic restarts
, the algorithm will use best efforts to restart the algorithm if it fails due to a
runtime error. This can help improve the algorithm's resilience to temporary outages such as a brokerage API
disconnection.

12
.

Click
Deploy
.

Data Updates
If you deploy local live algorithms that trade US Equities or US Equity Options, periodically update your US Equity
Security Master. Weekly updates are sufficient in most cases.

If you deploy local live algorithms that rely on universe data, download the latest data files every trading day.

For
examples of downloading Equity, Equity Option, and Index Option universe files, see
Universe Selection
.

To
update
alternative datasets that support universe selection
, see the CLI commands in their respective dataset
listing.

Historical Data
The historical data that's available from the Polygon data provider for
history requests
and
warm-up periods
depends on your Polygon data plan.

For more information about each plan, see the
Simple Pricing
page on the
Polygon website.

Pricing
To view the prices of the Polygon API packages, see the
Simple Pricing
page on the Polygon website.


## Page 97

Backtesting
Backtesting
Backtesting > Getting Started
Backtesting
Getting Started
Introduction
Backtesting is the process of simulating a trading algorithm on historical data. By running a backtest, you can
measure how the algorithm would have performed in the past. Although past performance doesn't guarantee
future results, an algorithm that has a proven track record can provide investors with more confidence when
deploying to live trading than an algorithm that hasn't performed favorably in the past.

If you run local backtests,
you can leverage your local data and hardware.

Run Backtests
Local Platform provides multiple
deployment targets
to enable you to run backtests on-premise and in the cloud.

To run a backtest,
open a project
and then click the
/
Backtest
icon. If the project successfully builds,
"Received backtest
backtestName
request" displays. If the backtest successfully launches, the IDE displays the
backtest results page
in a new tab. If the backtest fails to launch due to coding errors, the new tab displays the
error.

As the backtest executes, you can close Local Platform and Docker Desktop without interfering with the
backtest. Just don't quit Docker Desktop.

View All Backtests
Follow these steps to view all of the backtests of a project:

1
.

Open the project
that contains the backtests you want to view.

2
.

In the top-right corner of the IDE, click the
/
Backtest Results
icon.

A table containing all of the backtest results for the project is displayed. If there is a
play
icon to the left of the
name, it's a
backtest result
. If there is a
fast-forward
icon next to the name, it's an
optimization result
. The
Platform column displays the
deployment target
of the backtest.


## Page 98

3
.

(Optional)
In the top-right corner, select the
Show
field and then select one of the options from the drop-down
menu to filter the table by backtest or optimization results.

4
.

(Optional)
In the bottom-right corner, click the
Hide Error
check box to remove backtest and optimization
results from the table that had a runtime error.

5
.

(Optional)
Use the pagination tools at the bottom to change the page.

6
.

(Optional)
Click a column name to sort the table by that column.

7
.

Click a row in the table to open the results page of that backtest or optimization.

Rename Backtests
We give an arbitrary name (for example, "Smooth Apricot Chicken") to your backtest result files, but you can
follow these steps to rename them:

1
.

Open the
backtest history
of the project.

2
.

Hover over the backtest you want to rename and then click the
pencil
icon that appears.

3
.

Enter the new backtest name and then click
OK
.

To programmatically set the backtest name, call the
set_name
method.

For more information, see
Set Name and Tags
.

Results
The backtest results page and the
backtests
directory in your project show your algorithm's performance. Review
the results to see how your algorithm has performed during the backtest and to investigate how you might improve
your algorithm before live trading. For more information about backtest results, see
Results
.

Algorithm Lab Backtests
For information about cloud backtests through the Algorithm Lab, see
Getting Started
.

Get Backtest Id
self.set_name("Backtest Name")
PY

## Page 99

To get the backtest Id, see the first line of the
log file
. An example local backtest Id is 1710698424. An example
cloud backtest Id is 8b16cec0c44f75188d82f9eadb310e17.


## Page 100

Backtesting > Deployment
Backtesting
Deployment
Introduction
Deploy a backtest to simulate the historical performance of your trading algorithm. Since the same Lean engine is
used to run backtests and live trading algorithms, it's easy to transition from backtesting to live trading once you
are satisfied with the historical performance of your algorithm. If you find any issues with Lean or our historical
data, we'll resolve the issue.

Nodes
A
node
is a term to describe the compute hardware when your algorithm runs. We create "virtual nodes", which
enable you to spin up multiple backtests with your on-premise hardware. When you run multiple backtests, each
one runs in a separate container on the same host machine. To view all your virtual nodes, see the
Resources
panel
.

Concurrent Backtesting
Concurrent backtesting is the process of running multiple backtests at the same time. Concurrent backtesting
speeds up your strategy development because you don't have to wait while a single backtest finishes executing.

You can run as many concurrent backtests as your CPU and RAM will handle.

Build Projects

## Page 101

If the compiler finds errors during the build process, the IDE highlights the lines of code that caused the errors in
red. Your projects will automatically build after each keystroke. To manually build a project,
open the project
and
then click the
/
Build
icon.

Run Backtests
Local Platform provides multiple
deployment targets
to enable you to run backtests on-premise and in the cloud.

To run a backtest,
open a project
and then click the
/
Backtest
icon. If the project successfully builds,
"Received backtest
backtestName
request" displays. If the backtest successfully launches, the IDE displays the
backtest results page
in a new tab. If the backtest fails to launch due to coding errors, the new tab displays the
error.

As the backtest executes, you can close Local Platform and Docker Desktop without interfering with the
backtest. Just don't quit Docker Desktop.

Stop Backtests
To stop a running backtest,
stop the backtesting node
.


## Page 102

Backtesting > Results
Backtesting
Results
Introduction
The backtest results page and the
backtests
directory in your project show your algorithm's performance. Review
the results to see how your algorithm has performed during the backtest and to investigate how you might improve
your algorithm before live trading.

View Backtest Results
The backtest results page automatically displays when you
deploy a backtest
. The backtest results page presents
the equity curve, trades, logs, performance statistics, and much more information.

The content in the backtest results page updates as your backtest executes. You can close Local Platform without
interrupting the backtest as long as you keep Docker running. If you close the page, to open it again,
view all of the
project's backtests
. Only you can view the results of local backtests. If you run the backtest in QuantConnect
Cloud, only you can view its results unless you explicitly make the backtest public. If you delete a backtest result
or you are inactive for 12 months, we archive your backtest results.

The information on the backtest results page is also available in its raw form. To access it, see
View Result Files
.

Runtime Statistics

## Page 103

The banner at the top of the backtest results page displays the runtime statistics of your backtest.

The following table describes the default runtime statistics:

Statistic
Statistic
Description
Description
Equity
The total portfolio value if all of the holdings were sold at current market rates.

Fees
The total quantity of fees paid for all the transactions.

Holdings
The absolute sum of the items in the portfolio.

Net Profit
The dollar-value return across the entire trading period.

PSR
The probability that the estimated Sharpe ratio of an algorithm is greater than a
benchmark (1).

Return
The rate of return across the entire trading period.

Unrealized
The amount of profit a portfolio would capture if it liquidated all open positions
and paid the fees for transacting and crossing the spread.

Volume
The total value of assets traded for all of an algorithm's transactions.

To view the runtime statistics data in JSON format, open the
<organizationWorkspace>
/ <projectName> /
backtests / <unixTimestamp> / <algorithmId>.json
file and search for the
RuntimeStatistics
key.

To add a custom runtime statistic, see
Add Statistics
.

Built-in Charts
The backtest results page displays a set of built-in charts to help you analyze the performance of your algorithm.

The following table describes the charts displayed on the page:


## Page 104

Chart
Chart
Description
Description
Strategy Equity
A time series of equity and periodic returns.

Capacity
A time series of
strategy capacity
snapshots.

Drawdown
A time series of equity peak-to-trough value.

Benchmark
A time series of the benchmark closing price (SPY, by default).

Exposure
A time series of long and short exposure ratios.

Assets Sales Volume
A chart showing the proportion of total volume for each traded security.

Portfolio Turnover
A time series of the portfolio turnover rate.

Portfolio Margin
A stacked area chart of the portfolio margin usage. For more information about
this chart, see
Portfolio Margin Plots
.

To view the chart data in JSON format, open the
<organizationWorkspace>
/ <projectName> / backtests /
<unixTimestamp> / <algorithmId>.json
file and search for the
Charts
key.

Custom Charts
The results page shows the custom charts that you create.

Supported Chart Types
We support the following types of charts:

If you use
SeriesType.Candle
and plot enough values, the plot displays candlesticks. However, the
plot
method
only accepts one numerical value per time step, so you can't plot candles that represent the open, high, low, and
close values of each bar in your algorithm. The charting software automatically groups the data points you provide
to create the candlesticks, so you can't control the period of time that each candlestick represents.

To create other types of charts, save the plot data in the Object Store and then load it into the Research
Environment. In the Research Environment, you can
create other types of charts with third-party charting
packages
.

Supported Markers
When you create scatter plots, you can set a marker symbol. We support the following marker symbols:

Chart Quotas
If you execute backtests in QuantConnect Cloud, see
Custom Charts
for more information about the charting
quotas.

If you execute local backtests, the charting quotas are set by the
maximum-chart-series
and
maximum-data-points-per-chart-series
configuration settings
.


## Page 105

Demonstration
For more information about creating custom charts, see
Charting
.

Adjust Charts
You can manipulate the charts displayed on the backtest results page.

Toggle Charts
To display and hide a chart on the backtest results page, in the
Select Chart
section, click the name of a chart.

Toggle Chart Series
To display and hide a series on a chart on the backtest results page, click the name of a series at the top of a chart.

Adjust the Display Period
To zoom in and out of a time series chart on the backtest results page, perform either of the following actions:

Click the
1m
,
3m
,
1y
, or
All
period in the top-right corner of the chart.

Click a point on the chart and drag your mouse horizontally to highlight a specific period of time in the chart.


## Page 106

If you adjust the zoom on a chart, it affects all of the charts.

After you zoom in on a chart, slide the horizontal bar at the bottom of the chart to adjust the time frame that
displays.

Resize Charts
To resize a chart on the backtest results page, hover over the bottom-right corner of the chart. When the resize
cursor appears, hold the left mouse button and then drag to the desired size.

Move Charts
To move a chart on the backtest results page, click, hold, and drag the chart title.


## Page 107

Refresh Charts
Refreshing the charts on the backtest results page resets the zoom level on all the charts. If you refresh the charts
while your algorithm is executing, only the data that was seen by the Lean engine after you refreshed the charts is
displayed. To refresh the charts, in the
Select Chart
section, click the
reset
icon.

Key Statistics
The backtest results page displays many key statistics to help you analyze the performance of your algorithm.

Overall Statistics
The
Overview
tab on the backtest results page displays tables for Overall Statistics and Rolling Statistics. The
Overall Statistics table displays the following statistics:

Probabilistic Sharpe Ratio (PSR)
Total Trades
Average Loss
Drawdown
Net Profit
Loss Rate
Profit-Loss Ratio
Beta
Annual Variance
Tracking Error
Total Fees
Lowest Capacity Asset
Sharpe Ratio
Average Win
Compounding Annual Return
Expectancy
Win Rate
Alpha
Annual Standard Deviation
Information Ratio
Treynor Ratio
Estimated Strategy Capacity
Some of the preceding statistics are sampled throughout the backtest to produce a time series of rolling statistics.

The time series are displayed in the Rolling Statistics table.

To view the data from the Overall Statistics and Rolling Statistics tables in JSON format, open the
<organizationWorkspace>
/ <projectName> / backtests / <unixTimestamp> / <algorithmId>.json
file.

Research Guide

## Page 108

For information about the Research Guide, see
Research Guide
.

Reports
Backtest reports
provide a summary of your algorithm's performance during the backtest period. Follow these
steps to generate one:

1
.

Open the backtest results page for which you want to generate a report.

2
.

Click the
Report
tab.

3
.

If the project doesn't have a description, enter one and then click
Save
.

4
.

Click
Download Report
.

The report may take a minute to generate.

5
.

If the IDE says that the report is being generated, repeat step 4.

If you create a report for a local backtest, the report is stored in the
<organizationWorkspace>
/ <projectName> /
backtests / <unixTimestamp>
directory as
report.html
and
report.pdf
.

Customize the Report HTML
The
Report / template.html
file in the LEAN GitHub repository defines the stucture of the reports you generate. To
override the HTML file,
add a
report.html
file to your project
. To include some of the information and charts that
are in the default report, use the report keys in the
Report / ReportKey.cs
file in the LEAN GitHub repository. For
example, to add the
Sharpe ratio
of your backtest to the custom HTML file, use
{{$KPI-SHARPE}}
.

To include the
crisis event plots
in your report, add the
{{$HTML-CRISIS-PLOTS}}
key and then define the structure
of the individual plots inside of
<!--crisis
and
crisis-->
. Inside of this comment, you can utilize the
{{$TEXT-CRISIS-TITLE}}
and
{{$PLOT-CRISIS-CONTENT}}
keys. For example, the following HTML is the default
format for each crisis plot:

<!--crisis
<div class="col-xs-4">
<table class="crisis-chart table compact">
<thead>
<tr>
<th style="display: block; height: 75px;">{{$TEXT-CRISIS-TITLE}}</th>
</tr>
</thead>
<tbody>
<tr>
<td style="padding:0;">
<img src="{{$PLOT-CRISIS-CONTENT}}">
</td>
</tr>
</tbody>
</table>
</div>
crisis--&gt
To include the
algorithm parameters
in your report, add the
{{$PARAMETERS}}
key and then define the HTML
element inside of
<!--parameters
and
parameters-->
. Inside of this comment, you can use special keys

## Page 109

{{$KEY<parameterIndex>}}
and
{{$VALUE<parameterIndex>}}
, which represent the key and value of a single
parameter. For example, the following HTML is the default format for the parameters element:

<!--parameters
<tr>
<td class = "title"> {{$KEY0}} </td><td> {{$VALUE0}} </td>
<td class = "title"> {{$KEY1}} </td><td> {{$VALUE1}} </td>
</tr>
parameters--&gt
In the preceding example,
{{$KEY0}}
is the name of the first parameter in the algorithm and
{{$VALUE0}}
is its
value.

Customize the Report CSS
The
Report / css / report.css
file in the LEAN GitHub repository defines the style of the reports you generate. To
override the stylesheet,
add a
report.css
file to your project
.

Orders
The backtest results page displays the orders of your algorithm and you can view them on your local machine.

View in the GUI
To see the orders that your algorithm created, open the backtest results page and then click the
Orders
tab. If
there are more than 10 orders, use the pagination tools at the bottom of the Orders Summary table to see all of the
orders. Click on an individual order in the Orders Summary table to reveal all of the
order events
, which include:

Submissions
Fills
Partial fills
Updates
Cancellations
Option contract exercises and expiration
The timestamps in the Order Summary table are based in Eastern Time (ET).

Access the Order Summary CSV
To view the orders data in CSV format, open the backtest results page, click the
Orders
tab, and then click
Download Orders
. The content of the CSV file is the content displayed in the Orders Summary table when the
table rows are collapsed. The timestamps in the CSV file are based in Coordinated Universal Time (UTC). If you
download the order summary CSV for a local backtest, the file is stored in
<organizationWorkspace>
/
<projectName> / backtests / <unixTimestamp> / orders.csv
.

Access the Orders JSON
To view all of the content in the Orders Summary table, open the
<organizationWorkspace>
/ <projectName> /

## Page 110

backtests / <unixTimestamp> / <algorithmId>.json
file and search for the
Orders
key.

Access the Order Events JSON
To view all of the
order events
for a local backtest, open the
<organizationWorkspace>
/ <projectName> /
backtests / <unixTimestamp> / <algorithmId>-order-events.json
file.

Access in Jupyter Notebooks
To programmatically analyze orders, call the
read_backtest_orders
method or the
/backtests/orders/read
endpoint.

This method and endpoint only work if you deploy the algorithm in QC Cloud.

Insights
The backtest results page displays the insights of your algorithm and you can view the raw insight data on your
local machine.

View in the GUI
To see the insights your algorithm emit, open the backtest result page and then click the
Insights
tab. If there are
more than 10 insights, use the pagination tools at the bottom of the Insights Summary table to see all of the
insights. The timestamps in the Insights Summary table are based in Eastern Time (ET).

Open Raw JSON
To view the insights in JSON format, open the backtest result page, click the
Insights
tab, and then click
Download
Insights
. The timestamps in the CSV file are based in Coordinated Universal Time (UTC).

If you run a local backtest, the JSON file is also available in the
<organizationWorkspace>
/ <projectName> /
backtests / <unixTimestamp> / <algorithmId>-alpha-insights.json
file.

Logs
The backtest results page displays the
logs
of your backtest and you can view them on your local machine. The
timestamps of the statements in the log file are based in your
algorithm time zone
.

View in the GUI
To see the log file that was created throughout a backtest, open the backtest result page and then click the
Logs
tab.

To filter the logs, enter a search string in the
Filter logs
field.


## Page 111

Download Log Files
To download the log file that was created throughout a backtest, follow these steps:

1
.

Open the backtest result page.

2
.

Click the
Logs
tab.

3
.

Click
Download Logs
.

If you ran a local backtest, the log file is automatically saved on your local machine when the backtest completes.

Access Local Log Files
To view the log file of a local backtest, open the
<organizationWorkspace>
/ <projectName> / backtests /
<unixTimestamp> / <algorithmId>-log.txt
file.

Project Files
The backtest results page displays the project files used to run the backtest. To view the files, click the
Code
tab.

By default, the
main.py
file displays. To view other files in the project, click the file name and then select a different
file from the drop-down menu.

If you ran a local backtest, the project files are also available in the
<organizationWorkspace>
/ <projectName> /
backtests / <unixTimestamp> / code
directory.


## Page 112

View Result Files
To view the results files of local backtests,
run a local backtest
and then open the
<organizationWorkspace>
/
<projectName> / backtests / <unixTimestamp>
directory. The following table describes the initial contents of the
backtest result directories:

File/Directory
File/Directory
Description
Description
code /
A directory containing a copy of the files that were in
the project when you ran the backtest.

<backtestId>-alpha-results.json
Ex:

1967791529-alpha-results.json
A file containing all of the
backtest insights
. This file
only exists if you emit insights during the backtest.

<backtestId>-log.txt
Ex:

1967791529-log.txt
A file containing all of the
backtest logs
.

<backtestId>-order-events.json
Ex:

1967791529-order-events.json
A file containing all of the backtest
order events
.

<backtestId>.json
Ex:

1967791529.json
A file containing the following data:

Runtime statistics
Charts
The data in the
Overview
tab
The data in the
Orders
tab
The algorithm configuration settings
config
A file containing some configuration settings,
including the backtest Id, Docker container name,
and backtest name.

data-monitor-report-<backtestDate>
<unixTimestamp>.json
Ex:

data-monitor-report-20230614155459950.json
A file containing statistics on the algorithm's data
requests.

failed-data-requests-<backtestDate>
<unixTimestamp>.txt
Ex:

failed-data-requests-20230614155451004.txt
A file containing all the local data paths that LEAN
failed to load during the backtest.

log.txt
A file containing the syslog.

succeeded-data-requests-<backtestDate>
<unixTimestamp>.txt
Ex:

succeeded-data-requests-
20230614155451004.txt
A file containing all the local data paths that LEAN
successfully loaded during the backtest.

The backtest result directories can contain the following additional files if you request them:


## Page 113

File
File
Description
Description
Request Procedure
Request Procedure
orders.csv
A file containing all of the data
from the
Orders table
when the
table rows are collapsed.

See
Orders
report.html
and
report.pdf
A file containing the
backtest
report
See
Reports
View All Backtests
Follow these steps to view all of the backtests of a project:

1
.

Open the project
that contains the backtests you want to view.

2
.

In the top-right corner of the IDE, click the
/
Backtest Results
icon.

A table containing all of the backtest results for the project is displayed. If there is a
play
icon to the left of the
name, it's a
backtest result
. If there is a
fast-forward
icon next to the name, it's an
optimization result
. The
Platform column displays the
deployment target
of the backtest.

3
.

(Optional)
In the top-right corner, select the
Show
field and then select one of the options from the drop-down
menu to filter the table by backtest or optimization results.

4
.

(Optional)
In the bottom-right corner, click the
Hide Error
check box to remove backtest and optimization
results from the table that had a runtime error.

5
.

(Optional)
Use the pagination tools at the bottom to change the page.

6
.

(Optional)
Click a column name to sort the table by that column.

7
.

Click a row in the table to open the results page of that backtest or optimization.

Rename Backtests
We give an arbitrary name (for example, "Smooth Apricot Chicken") to your backtest result files, but you can
follow these steps to rename them:

1
.

Hover over the backtest you want to rename and then click the
pencil
icon that appears.

2
.

Enter the new backtest name and then click
OK
.


## Page 114

To programmatically set the backtest name, call the
set_name
method.

For more information, see
Set Name and Tags
.

Clone Backtests
Hover over the backtest you want to clone, and then click the
clone
icon that appears to clone the backtest.

A new project is created with the backtest code files.

Delete Backtests
Hover over the backtest you want to delete, and then click the
trash can
icon that appears to delete the backtest.

self.set_name("Backtest Name")
PY

## Page 115

Backtesting > Debugging
Backtesting
Debugging
Introduction
The debugger is a built-in tool to help you debug coding errors while backtesting. The debugger enables you to
slow down the code execution, step through the program line-by-line, and inspect the variables to understand the
internal state of the program.

Local debugging only works with local projects. Locally debugging cloud projects is not currently supported.

Requirements
You need to install v2023.4.0 of
Microsoft's Python VS Code extension
to run the debugger.

Breakpoints
Breakpoints are lines in your algorithm where execution pauses. You need at least one breakpoint in your code
files to start the debugger.

Open a project
to start adjusting its breakpoints.

Add Breakpoints
Click to the left of a line number to add a breakpoint on that line.

Edit Breakpoint Conditions
Follow these steps to customize what happens when a breakpoint is hit:

1
.

Right-click the breakpoint and then click
Edit Breakpoint...

.

2
.

Click one of the options in the following table:

Option
Option
Additional Steps
Additional Steps
Description
Description
Expression
Enter an expression and then
press
Enter
.

The breakpoint only pauses the
algorithm when the expression is
true.

Hit Count
Enter an integer and then press
Enter
.

The breakpoint doesn't pause the
algorithm until its hit the number
of times you specify.

Enable and Disable Breakpoints

## Page 116

To enable a breakpoint, right-click it and then click
Enable Breakpoint
.

To disable a breakpoint, right-click it and then click
Disable Breakpoint
.

Follow these steps to enable and disable all breakpoints:

1
.

In the left navigation menu, click the
Run and Debug
icon.

2
.

In the Run and Debug panel, hover over the
Breakpoints
section and then click the
Toggle Active
Breakpoints
icon.

Remove Breakpoints
To remove a breakpoint, right-click it and then click
Remove Breakpoint
.

Follow these steps to remove all breakpoints:

1
.

In the left navigation menu, click the
Run and Debug
icon.

2
.

In the Run and Debug panel, hover over the
Breakpoints
section and then click the
Remove All
Breakpoints
icon.

Launch Debugger
Follow these steps to launch the debugger:

1
.

Open the project
you want to debug.

2
.

In your project's code files, add at least one breakpoint.

3
.

Click the
Debug
icon.

If the Run and Debug panel is not open, it opens when the first breakpoint is hit.

Control Debugger
After you launch the debugger, you can use the following buttons to control it:


## Page 117

Button
Button
Name
Name
Default Keyboard
Default Keyboard
Shortcut
Shortcut
Description
Description
Continue
Continue execution until
the next breakpoint
Step Over
Alt+F10
Step to the next line of
code in the current or
parent scope
Step Into
Alt+F11
Step into the definition
of the function call on
the current line
Restart
Shift+F11
Restart the debugger
Disconnect
Shift+F5
Exit the debugger
Inspect Variables
After you launch the debugger, you can inspect the state of your algorithm as it executes each line of code. You
can inspect local variables or custom expressions.

The values of variables in your algorithm are formatted in the
IDE to improve readability. For example, if you inspect a variable that references a DataFrame, the debugger
represents the variable value as the following:

Local Variables
The
Variables
section of the Run and Debug panel shows the local variables at the current breakpoint. If a variable
in the panel is an object, click it to see its members. The panel updates as the algorithm runs.


## Page 118

Follow these steps to update the value of a variable:

1
.

In the Run and Debug panel, right-click a variable and then click
Set Value
.

2
.

Enter the new value and then press
Enter
.

Custom Expressions
The
Watch
section of the Run and Debug panel shows any custom expressions you add. For example, you can add
an expression to show the current date in the backtest.

Follow these steps to add a custom expression:

1
.

Hover over the
Watch
section and then click the
plus
icon that appears.

2
.

Enter an expression and then press
Enter
.


## Page 119

Backtesting > Troubleshooting
Backtesting
Troubleshooting
Introduction
This page explains some common troubleshooting topics that arise for backtests.

Speed Issues
If you notice that backtests run faster in QuantConnect Cloud than on-premise, it's likely because we host special
hardware that's optimized for LEAN. For more information about our hardware, see
Backtesting Nodes
.

Local and Cloud Result Differences
If your algorithm produces different results when you backtest it in QuantConnect Cloud versus on-premise, it's
usually because of differences in data. For example, if you don't have the latest version of the
US Equity Security
Master
, you will likely be missing some splits and dividends, which impact the historical prices of adjusted data. In
this case, to avoid differences in the backtest results, update your local copy of the US Equity Security Master
every day. For more information about downloading data from the Dataset Market so you have the same data on-
premise as in QuantConnect Cloud, see
Downloading Data
.


## Page 120

Research
Research
Research > Getting Started
Research
Getting Started
Introduction
The Research Environment is a
Jupyter notebook
-based, interactive commandline environment where you can
access your local data or our cloud data through the
QuantBook
class. The environment supports both Python and
C#. If you use Python, you can
import code from the code files in your project into the Research Environment
to aid
development.


## Page 121

Before you run backtests, we recommend testing your hypothesis in the Research Environment. It's easier to
perform data analysis and
produce plots in the Research Environment
than in a backtest.

Before backtesting or live trading with machine learning models, you may find it beneficial to train them in the
Research Environment, save them in the Object Store, and then load them from the Object Store into the
backtesting and live trading environment
In the Research Environment, you can also use the QuantConnect API to
import your backtest results
for further
analysis.

Note: This chapter is an introduction to the Research Environment for Local Platform. For more comprehensive
information on using research notebooks, see our dedicated
Research Environment
documentation.

Example
The following snippet demonstrates how to use the Research Environment to plot the price and Bollinger Bands of
the S&P 500 index ETF, SPY:

Open Notebooks
Local Platform provides multiple
deployment targets
to enable you to open notebooks on-premise and in
# Create a QuantBook
qb = QuantBook()
# Add an asset.

symbol = qb.add_equity("SPY").symbol
# Request some historical data.

history = qb.history(symbol, 360, Resolution.DAILY)
# Calculate the Bollinger Bands.

bbdf = qb.indicator(BollingerBands(30, 2), symbol, 360, Resolution.DAILY)
# Plot the data
bbdf[['price', 'lowerband', 'middleband', 'upperband']].plot();
PY

## Page 122

QuantConnect Cloud. Each new project you create contains a notebook file by default. Follow these steps to open
it:

1
.

Open the project
.

2
.

In the left navigation menu, click the
Explorer
icon.

3
.

In the Explorer panel, expand the
QC (Workspace)
section.

4
.

Click the
research.ipynb
file.

Run Notebook Cells
Notebooks are a collection of cells where you can write code snippets or MarkDown. To execute a cell, press
Shift+Enter
.

The following describes some helpful keyboard shortcuts to speed up your research:

Keyboard Shortcut
Keyboard Shortcut
Description
Description
Shift+Enter
Run the selected cell.

a
Insert a cell above the selected cell.

b
Insert a cell below the selected cell.

x
Cut the selected cell.

v
Paste the copied or cut cell.

z
Undo cell actions.

Stop Nodes
Follow these steps to stop a research node:

1
.

If you opened the research notebook on Local Platform,
close the notebook file
.

2
.

In the
Resources panel
, click the
stop
button next to the research node you want to stop.

3
.

In the Visual Studio Code window, click
Yes
.

Add Notebooks
Follow these steps to add notebook files to a project:


## Page 123

1
.

Open the project
.

2
.

In the right navigation menu, click the
Explorer
icon.

3
.

In the Explorer panel, expand the
QC (Workspace)
section.

4
.

Click the
New File
icon.

5
.

Enter
fileName
.ipynb
.

6
.

Press
Enter
.

Rename Notebooks
Follow these steps to rename a notebook in a project:

1
.

Open the project
.

2
.

In the left navigation menu, click the
Explorer
icon.

3
.

In the Explorer panel, right-click the notebook you want to rename and then click
Rename
.

4
.

Enter the new name and then press
Enter
.

The following directory names are reserved:

.ipynb_checkpoints
,
.idea
,
.vscode
,
__pycache__
,
bin
,
obj
,
backtests
,
live
,
optimizations
,
storage
, and
report
.

Delete Notebooks
Follow these steps to delete a notebook in a project:

1
.

Open the project
.

2
.

In the left navigation menu, click the
Explorer
icon.

3
.

In the Explorer panel, right-click the notebook you want to delete and then click
Delete Permanently
.

4
.

Click
Delete
.

Learn Jupyter
The following table lists some helpful resources to learn Jupyter:

Type
Type
Name
Name
Producer
Producer
Text
Jupyter Tutorial
tutorialspoint
Text
Jupyter Notebook Tutorial: The
Definitive Guide
DataCamp
Text
An Introduction to DataFrame
Microsoft Developer Blogs

## Page 125

Research > Deployment
Research
Deployment
Introduction
This page is an introduction to the Research Environment for the Local Platform Lab. For more comprehensive
information on using research notebooks, see the
Research Environment
documentation product.

Nodes
A
node
is a term to describe the compute hardware when your notebook runs. We create "virtual nodes", which
enable you to spin up multiple research notebook with your on-premise hardware. When you run multiple
notebooks, each one runs in a separate container on the same host machine. To view all your virtual nodes, see
the
Resources panel
.

Concurrent Research
Concurrent research is the process of running multiple notebooks at the same time. Concurrent research speeds
up your research process because you don't have to wait while a cell from a notebook finishes executing. You can
run as many concurrent local notebooks as your CPU and RAM can handle.

Deployment Targets
Local Platform provides multiple
deployment targets
to enable you to
open notebooks
on-premise and in
QuantConnect Cloud. When you open a notebook, it uses the hardware and data that's available on the

## Page 126

deployment target machine.

Select Kernel
When you
open a notebook
, it automatically tries to connect to the correct Jupyter server and select the correct
kernel. If it doesn't correctly select the kernel, the top-right corner of the notebook displays a
Select Kernel
button
and the notebook won't let you run any of the cells. If this occurs, follow these steps to fix the issue:

1
.

In the top-right corner of the notebook, click
Select Kernel
.

2
.

In the Select Kernel window, click
QuantConnect Research Server Collection
.

3
.

In the Select a Jupyter Server window, click the first option.

4
.

In the Select a Kernel window, click
Foundation-Py-Default
.

Save Notebooks
To save notebooks, press
CTRL+S
.

When you save a notebook, it saves the content of the cells. If you
stop the Research Environment node
or even
just
close the notebook
, when you
open the notebook
again, you'll see the cell output. However, if you stop the
Research Environment node and
close the project
, you'll need to run the cells again to generate the output.


## Page 127

Optimization
Optimization
Optimization > Getting Started
Optimization
Getting Started
Introduction
Parameter optimization is the process of finding the optimal algorithm parameters to maximize or minimize an
objective function. For instance, you can optimize your indicator parameters to maximize the
Sharpe ratio
that your
algorithm achieves over a backtest. Optimization can help you adjust your strategy to achieve better backtesting
performance, but be wary of overfitting. If you select parameter values that model the past too closely, your
algorithm may not be robust enough to perform well using out-of-sample data.

Launch Optimization Jobs
Local Platform provides multiple
deployment targets
to enable you to run backtests on-premise and in
QuantConnect Cloud.

You need the following to optimize parameters:

At least one
algorithm parameter in your project
.

The
GetParameter
method
in your project.

A successful backtest of the project.

Follow these steps to optimize parameters:

1
.

Open the project
that contains the parameters you want to optimize.

2
.

In the top-right corner of the IDE, click the
/
Optimize
icon.

3
.

On the Optimization page, in the
Parameter & Constraints
section, enter the name of the parameter to
optimize.

The parameter name must match a parameter name in the Project panel.

4
.

Enter the minimum and maximum parameter values.

5
.

Click the
gear
icon next to the parameter and then enter a step size.

6
.

If you want to add another parameter to optimize, click
Add Parameter
.

You can optimize a maximum of three parameters. To optimize more parameters,
run local optimizations with
the CLI
.

7
.

If you want to add
optimization constraints
, follow these steps:


## Page 128

1
.

Click
Add Constraint
.

2
.

Click the
target
field and then select a
target
from the drop-down menu.

3
.

Click the
operation
field and then an operation from the drop-down menu.

4
.

Enter a constraint value.

8
.

If you are deploying to QuantConnect Cloud, in the
Estimated Number and Cost of Backtests
section, click an
optimization node
and then select a maximum number of nodes to use.

9
.

In the
Strategy & Target
section, click the
Choose Optimization Strategy
field and then select a
strategy
from
the drop-down menu.

10
.

Click the
Select Target
field and then select a target from the drop-down menu.

The target (also known as objective) is the performance metric the optimizer uses to compare the backtest
performance of different parameter values.

11
.

Click
Maximize
or
Minimize
to maximize or minimize the optimization target, respectively.

12
.

Click
Launch Optimization
.

The optimization results page displays. If you deploy a local optimization job, you can close Local Platform
and Docker Desktop as the optimization job runs without interfering with the backtests. Just don't quit Docker
Desktop. If you deploy the optimization job to QuantConnect Cloud, you can close Local Platform and Docker
Desktop without interrupting with the backtests because the nodes are processing on our servers.

To abort a running optimization job, in the Status panel, click
Abort
and then click
Yes
.

View Individual Backtest Results
The optimization results page displays a Backtests table that includes all of the backtests that ran during the
optimization job. The table lists the parameter values of the backtests in the optimization job and their resulting
values for the objectives.

Open the Backtest Results Page
To open the
backtest result page
of one of the backtests in the optimization job, click a backtest in the table.


## Page 129

Download the Table
To download the table, right-click one of the rows, and then click
Export > CSV Export
.

Filter the Table
Follow these steps to apply filters to the Backtests table:

1
.

On the right edge of the Backtests table, click
Filters
.

2
.

Click the name of the column to which you want the filter to be applied.

3
.

If the column you selected is numerical, click the
operation
field and then select one of the operations from
the drop-down menu.

4
.

Fill the fields below the operation you selected.

Toggle Table Columns
Follow these steps to hide and show columns in the Backtests table:

1
.

On the right edge of the Backtests table, click
Columns
.

2
.

Select the columns you want to include in the Backtests table and deselect the columns you want to exclude.

Sort the Table Columns
In the Backtests table, click one of the column names to sort the table by that column.

View All Optimizations
Follow these steps to view all of the optimization results of a project:

1
.

Open the project
that contains the optimization results you want to view.

2
.

At the top of the IDE, click the
/
Results
icon.

A table containing all of the backtest and optimization results for the project is displayed. If there is a
play
icon
to the left of the name, it's a
backtest result
. If there is a
fast-forward
icon next to the name, it's an
optimization results.


## Page 130

3
.

(Optional)
In the top-right corner, select the
Show
field and then select one of the options from the drop-down
menu to filter the table by backtest or optimization results.

4
.

(Optional)
In the bottom-right corner, click the
Hide Error
check box to remove backtest and optimization
results from the table that had a runtime error.

5
.

(Optional)
Use the pagination tools at the bottom to change the page.

6
.

(Optional)
Click a column name to sort the table by that column.

7
.

Click a row in the table to open the results page of that backtest or optimization.

Rename Optimizations
We give an arbitrary name (for example, "Smooth Apricot Chicken") to your optimization result files, but you can
follow these steps to rename them:

1
.

Hover over the optimization you want to rename and then click the
pencil
icon that appears.

2
.

Enter the new name and then press
Enter
.

Delete Optimizations
Hover over the optimization you want to delete and then click the
trash can
icon that appears to delete the
optimization result.

Result Files
To view the results files of a local optimization job, open the
<organizationWorkspace>
/ <projectName> /
optimizations / <optimizationName>
directory. The following table describes the initial contents of the optimization
result directories:


## Page 131

File/Directory
File/Directory
Description
Description
code /
A directory containing a copy of the files that were in
the project when you ran the optimization.

<backtestId> /
Ex:

1c5b8eff-89c0-432f-98c7-60b73265b188 /
A directory containing the
backtest result files
for
one of the backtest in the optimization job. There is
separate directory for each backtest in the
optimization job.

log.txt
A file containing the syslog.

config
A file containing some configuration settings,
including the optimization Id, Docker container name,
and optimization name.

optimizer-config.json
A file containing some configuration settings,
including the parameters, strategy, and constrains.

optimization-result-<optimizationId>.json
Ex:

optimization-result-2455523408.json
A file containing additional results, including runtime
statistics.

Algorithm Lab Optimizations
For information about cloud optimizations through the Algorithm Lab, see
Getting Started
.

Get Optimization Id
To get the optimization Id,
open the optimization result page
and then scroll down to the table that shows the
individual backtest results
. The optimization Id is at the top of the table. An example local optimization Id is
2726379566. An example cloud optimization Id is O-696d861d6dbbed45a8442659bd24e59f.


## Page 132

Live Trading
Live Trading
Live Trading > Getting Started
Live Trading
Getting Started
Introduction
A live algorithm is an algorithm that trades in real-time with real market data. Local Platform provides multiple
deployment targets
to enable you to run live algorithms on-premise and in QuantConnect Cloud. If you run live
algorithms on-premise, you are prone to downtime from power outages, computer crashes, and natural disasters.

If you don't want to be at risk to these, run your algorithms on QuantConnect Cloud
Deploy Live Algorithms
Follow these steps to deploy a live trading algorithm with the
Interactive Brokers (IB)
brokerage:

1
.

Open the project
that you want to deploy.

2
.

Click the
/
Deploy Live
icon.

3
.

On the Deploy Live page, click the
Brokerage
field and then click
Interactive Brokers
from the drop-down
menu.

4
.

Enter your
IB
user name, ID, and password.

If you use
IB
data provider and trade with a paper trading account, you need to share the market data
subscription with your paper trading account. For instructions on sharing market data subscription, see
Account Types
.

Your account details are not saved on QuantConnect.

5
.

In the
Weekly Restart UTC
field, enter the Coordinated Universal Time (UTC) time of when you want to
receive notifications on Sundays to re-authenticate your account connection.

For example, 4 PM UTC is equivalent to 11 AM Eastern Standard Time, 12 PM Eastern Daylight Time, 8 AM
Pacific Standard Time, and 9 AM Pacific Daylight Time. To convert from UTC to a different time zone, see the
UTC Time Zone Converter
on the UTC Time website.

If your IB account has 2FA enabled, you receive a notification on your IB Key device every Sunday to re-
authenticate the connection between IB and your live algorithm. If you don't re-authenticate before the
timeout period, your algorithm quits executing.

6
.

Click the
Node
field and then click the live trading node that you want to use from the drop-down menu.


## Page 133

7
.

(Optional)
In the
Data Provider
section, click
Show
and change the data provider or add additional providers.

8
.

(Optional)
If you are deploying to QuantConnect Cloud,
set up notifications
.

9
.

Configure the
Automatically restart algorithm
setting.

By enabling
automatic restarts
, the algorithm will use best efforts to restart the algorithm if it fails due to a
runtime error. This can help improve the algorithm's resilience to temporary outages such as a brokerage API
disconnection.

10
.

Click
Deploy
.

11
.

If your IB account has 2FA enabled, tap the notification on your IB Key device and then enter your pin.

The deployment process can take up to 5 minutes. When the algorithm deploys, the live results page displays. If
you know your brokerage positions before you deployed, you can verify they have been loaded properly by
checking your equity value in the runtime statistics, your cashbook holdings, and your position holdings.

To deploy a live algorithm with a different brokerage, see the
Deploy Live Algorithms
section of the
brokerage
integration documentation
.

Stop Live Algorithms
The live trading results page has a
Stop
button to immediately stop your algorithm from executing. When you stop
a live algorithm, your portfolio holdings are retained. Stop your algorithm if you want to perform any of the
following actions:

Update your project's code files
Update the settings you entered into the deployment command
Place manual orders through your brokerage account
Furthermore, if you receive new securities in your portfolio because of a reverse merger, you also need to stop
and redeploy the algorithm.

LEAN actively terminates live algorithms when it detects interference outside of the algorithm's control to avoid
conflicting race conditions between the owner of the account and the algorithm, so avoid manipulating your
brokerage account and placing manual orders on your brokerage account while your algorithm is running. If you
need to adjust your brokerage account holdings, stop the algorithm, manually place your trades, and then redeploy
the algorithm.

Follow these steps to stop your algorithm:

1
.

Open your algorithm's live results page.

2
.

Click
Stop
.

3
.

Click
Stop
again.

Liquidate Live Algorithms
The live results page has a
Liquidate
button that acts as a "kill switch" to sell all of your portfolio holdings. If your
algorithm has a bug in it that caused it to purchase a lot of securities that you didn't want, this button let's you

## Page 134

easily liquidate your portfolio instead of placing many manual trades. When you click the
Liquidate
button, if the
market is open for an asset you hold, the algorithm liquidates it with market orders. If the market is not open, the
algorithm places market on open orders. After the algorithm submits the liquidation orders, it stops executing.

Follow these steps to liquidate your positions:

1
.

Open your algorithm's live results page.

2
.

Click
Liquidate
.

3
.

Click
Liquidate
again.

Update Live Algorithms
If you need to adjust your algorithm's project files or
parameter values
, stop your algorithm, make your changes,
and then redeploy your algorithm. You can't adjust your algorithm's code or parameter values while your algorithm
executes.

To update parameters in live mode, add a
Schedule Event
that
downloads
a remote file and uses its contents to
update the parameter values.

Clear Live Algorithms History
When you stop and redeploy a live algorithm, your project's live results is retained between the deployments. To
clear the live results history,
clone the project
and then redeploy the cloned version of the project.

Data Providers
Local Platform currently supports several
brokerage data providers
. To use other data providers,
contact us
.

Result Files
When you deploy a live algorithm, the
live results page
automatically displays. To view the results in their raw form,
open the
<organizationWorkspace>
/ <projectName> / live / <timeStamp>
directory. The following table describes
the initial contents of the live result directories:

def initialize(self):

self.parameters = { }
if self.live_mode:

def download_parameters():

content = self.download(url_to_remote_file)
# Convert content to self.parameters
self.schedule.on(self.date_rules.every_day(), self.time_rules.every(timedelta(minutes=1)),
download_parameters)
PY

## Page 135

File/Directory
File/Directory
Description
Description
code /
A directory containing a copy of the files that were in
the project when you deployed the algorithm.

L-<deploymentId>.json
Ex:

L-3712451018.json
A file containing the following data:

Holdings and cash
Account currency
Charts
Orders
Runtime statistics
Server statistics
L-<deploymentId>-<date>_minute.json
Ex:

L-3712451018-2023-06-22_minute.json
A file similiar to the
L-<deploymentId>.json
file, but
the values of the chart data are only sampled every
10 minutes.

L-<deploymentId>-<date>_10minute.json
Ex:

L-3712451018-2023-06-22_10minute.json
A file similiar to the
L-<deploymentId>.json
file, but
the values of the chart data are only sampled every
10 minutes.

L-<deploymentId>-
<date>_second_Strategy%20Equity.json
Ex:

L-3712451018-2023-06-22-
19_second_Strategy%20Equity.json
A file containing the algorithm holdings, chart, and
orders. The values of the chart data are sampled
every few seconds.

L-<deploymentId>-log.txt
Ex:

L-3712451018
A file containing all of the live trading logs.

log.txt
A file containing the syslog.

config
A file containing some configuration settings,
including the deployment Id, brokerage name, and
Docker container name.

Algorithm Lab Live Algorithms
For information about live trading in the cloud through the Algorithm Lab, see
Getting Started
.

Get Deployment Id
To get the live deployment Id, open the
log file
and enter "Launching analysis for" into the search bar.

The log file
shows all of the live deployment Ids for the project.

An example local deployment Id is L-3554110262.

An example
cloud deployment Id is L-6bf91128391608d0728ff90b81bfca41.

If you have deployed the project multiple times,
use the most recent deployment Id in the log file.


## Page 136

Object Store
Object Store
Introduction
The Object Store is an organization-specific key-value storage location to save and retrieve data. Similar to a
dictionary or hash table, a key-value store is a storage system that saves and retrieves objects by using keys. A
key is a unique string that is associated with a single record in the key-value store and a value is an object being
stored. Some common use cases of the Object Store include the following:

Transporting data between the backtesting environment and the research environment.

Training machine learning models in the research environment before deploying them to live trading.

The Object Store is shared across the entire organization. Using the same key, you can access data across all
projects in an organization.

Supported Types
The Object Store has helper methods to store strings and bytes.

To store an object that is in a different format, you need to encode it to one of the supported data types. For
instance, if you train a machine learning model and it is in binary format, encode it into base 64 before saving it.

The Object Store also has helper methods to retrieve the stored objects.

For complete examples of using the Object Store, see
Object Store
.

Storage Location
The Object Store is organization-specific. When you
save data in the Object Store
, it creates a new file in the
<organizationWorkspace>
/ storage / <projectName>
directory and names the file with the key you provide. To
access the storage data of project A from project B, include the project id of project A to the key.

Research to Live Considerations
When you deploy a live algorithm, you can access the data within minutes of modifying the Object Store. Ensure
your algorithm is able to handle a changing dataset.

Delete Storage
self.object_store.save(string_key, string_value)
self.object_store.save_bytes(bytes_key, bytes_value)
string_value = self.object_store.read(string_key)
bytes_value = self.object_store.read_bytes(bytes_key)
PY
PY

## Page 137

To free up storage space, delete the key-value pairs in the Object Store by calling the
delete
method with a key.

Alternatively, delete the files in
<organizationWorkspace>
/ <projectName> / storage
directory.

self.object_store.delete(key)
PY