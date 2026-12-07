{
  "nbformat": 4,
  "nbformat_minor": 0,
  "metadata": {
    "colab": {
      "provenance": []
    },
    "kernelspec": {
      "name": "python3",
      "display_name": "Python 3"
    },
    "language_info": {
      "name": "python"
    }
  },
  "cells": [
    {
      "cell_type": "code",
      "execution_count": 5,
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "dEfPL-artQfT",
        "outputId": "18a8ec07-057a-4971-d4fa-6b0b2af35f3f"
      },
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "Optimal value: 5\n",
            "1WA24CS084_BHARGAV DALVI\n"
          ]
        }
      ],
      "source": [
        "\n",
        "# Minimax Search with Alpha-Beta Pruning\n",
        "\n",
        "# Function to find maximum value\n",
        "def max_value(tree, node, alpha, beta):\n",
        "\n",
        "    # Check if node is a leaf node\n",
        "    if node not in tree:\n",
        "        return node\n",
        "\n",
        "    v = float('-inf')\n",
        "\n",
        "    for child in tree[node]:\n",
        "\n",
        "        v = max(v, min_value(tree, child, alpha, beta))\n",
        "\n",
        "        # Alpha-Beta pruning\n",
        "        if v >= beta:\n",
        "            return v\n",
        "\n",
        "        alpha = max(alpha, v)\n",
        "\n",
        "    return v\n",
        "\n",
        "\n",
        "# Function to find minimum value\n",
        "def min_value(tree, node, alpha, beta):\n",
        "\n",
        "    # Check if node is a leaf node\n",
        "    if node not in tree:\n",
        "        return node\n",
        "\n",
        "    v = float('inf')\n",
        "\n",
        "    for child in tree[node]:\n",
        "\n",
        "        v = min(v, max_value(tree, child, alpha, beta))\n",
        "\n",
        "        # Alpha-Beta pruning\n",
        "        if v <= alpha:\n",
        "            return v\n",
        "\n",
        "        beta = min(beta, v)\n",
        "\n",
        "    return v\n",
        "\n",
        "\n",
        "# Alpha-Beta Search function\n",
        "def alpha_beta_search(tree, root):\n",
        "\n",
        "    alpha = float('-inf')\n",
        "    beta = float('inf')\n",
        "\n",
        "    best_value = max_value(tree, root, alpha, beta)\n",
        "\n",
        "    return best_value\n",
        "\n",
        "\n",
        "# Game tree\n",
        "tree = {\n",
        "    'A': ['B', 'C'],\n",
        "    'B': ['D', 'E'],\n",
        "    'C': ['F', 'G'],\n",
        "    'D': [3, 5],\n",
        "    'E': [6, 9],\n",
        "    'F': [1, 2],\n",
        "    'G': [0, -1]\n",
        "}\n",
        "\n",
        "# Execute algorithm\n",
        "result = alpha_beta_search(tree, 'A')\n",
        "\n",
        "print(\"Optimal value:\", result)\n",
        "\n",
        "\n",
        "print(\"1WA24CS084_BHARGAV DALVI\")\n"
      ]
    }
  ]
}