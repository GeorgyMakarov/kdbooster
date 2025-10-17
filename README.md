# Kernel Density Based Separation Booster

## Motivation

The definition of a good feature for clustering is fundamentally different from that in supervised learning. A good feature is one that reveals and drives the underlying, natural groupings within the data. The key characteristics that make a valuable feature:

- High Inter-Cluster Variance (Discrimination) contributes to forming distinct clusters supported by statistically different means between different parts of the feature's distribution.  

- Low Intra-Cluster Variance (Cohesion) prevents cluster intersection and forms a high signal-to-noise ratio.  

- Orthogonality prevents bias in distance-based algorithms and allows each feature to contribute individually.  

In many cases, binning categorical variables can help improve clustering quality, but it proved to be of no use in this particular case. While categorical features address the non-linearity and noise questions, they do not help in boosting separability. This led us to a custom solution based on multiple transformations:

- Log-transform a feature preserving the sign of negative values and adjusting zeros by 0.001 to prevent division by zero problem. This step reduces the impact from very large values keeping the smaller values relatively intact.  

- Use a robust scaler to scale the feature reducing the variance even further.  

- Apply a kernel density based function that will sort the feature by density of its regions using the density as a parameter controlling for the number of regions.  

- Apply a transformation function that will make the densities of all regions equal to the maximum density, thus increasing both, the discrimination and the cohesion. 

![Example result](chart.png)
