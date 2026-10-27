# EigenMath


## Overview

Is a math library implemented using pure python **without** using any additional libraries. It covers most common and needed math operations from basics, numerical methods to advanced linear algebra and calculus.

## Requirements
Requires python <code> 3.10 </code> or newer.

## Installation
- Make sure you are using **required python version**. <br>
To show your currently running python **execute**: <br> <code>python --version</code>

- In the your project root, execute: <br>
<code> py -m venv .venv </code> <br>
To create working virtual environment

- Your terminal should show <code>(.venv)</code> at the beginning. <br> If it isn't active, run: <br>
<code>.\.venv\Scripts\Activate.ps1 </code>

- Make sure the terminal is inside your EigenMath project root. Execute: <br> <code> python -m pip install -e .</code>
- Verify the installation: <br> <code>python -m pip show eigenmath </code> <br> You should see metadata including the package name, version <code>x.x.x </code>, and an editable project location.

- Verify the import: <br> <code> python -c "import eigenmath; print(eigenmath.__file__)"</code>

## Running Tests
To run test, activate the **EigenMath** virtual environment and run this command from the project root: <br> <code> python -m unittest discover -s tests -v </code>