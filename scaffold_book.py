from pathlib import Path

chapters = [
    ("01-introduction", "Introduction", ["Machine Learning", "Learning Problems"]),
    ("02-probability-distributions", "Probability Distributions", ["Binary Variables", "Multivariate Gaussian"]),
    ("03-linear-models-for-regression", "Linear Models for Regression", ["Linear Basis Functions", "Bayesian Linear Regression"]),
    ("04-linear-models-for-classification", "Linear Models for Classification", ["Discriminant Functions", "Probabilistic Generative Models"]),
    ("05-neural-networks", "Neural Networks", ["Feed-forward Networks", "Error Backpropagation"]),
    ("06-kernel-methods", "Kernel Methods", ["Dual Representations", "Kernel Functions"]),
    ("07-sparse-kernel-machines", "Sparse Kernel Machines", ["Maximum Margin Classifiers", "Relevance Vector Machines"]),
    ("08-graphical-models", "Graphical Models", ["Bayesian Networks", "Markov Random Fields"]),
    ("09-mixture-models-and-em", "Mixture Models and EM", ["K-means Clustering", "Expectation-Maximization"]),
    ("10-approximate-inference", "Approximate Inference", ["Variational Inference", "Variational Mixtures"]),
    ("11-sampling-methods", "Sampling Methods", ["Basic Sampling Algorithms", "Markov Chain Monte Carlo"]),
    ("12-continuous-latent-variables", "Continuous Latent Variables", ["Principal Component Analysis", "Probabilistic PCA"]),
    ("13-sequential-data", "Sequential Data", ["Markov Models", "Hidden Markov Models"]),
    ("14-combining-models", "Combining Models", ["Mixture of Experts", "Boosting"]),
]

root = Path(__file__).parent
chapters_dir = root / "chapters"
chapters_dir.mkdir(exist_ok=True)

for folder, title, sections in chapters:
    directory = chapters_dir / folder
    directory.mkdir(parents=True, exist_ok=True)

    content = f"""# {title}

This chapter contains notes, derivations, examples, and exercises.

## {sections[0]}

Add chapter notes here.

## {sections[1]}

Add mathematical derivations and implementation examples here.
"""
    (directory / "index.qmd").write_text(content)

index = """# Pattern Recognition and Machine Learning

Personal study notes and implementations following the structure of
*Pattern Recognition and Machine Learning*.

## Contents

The chapters are organized according to the book's chapter structure.
"""

(root / "index.qmd").write_text(index)