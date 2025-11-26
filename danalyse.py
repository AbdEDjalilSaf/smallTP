import pandas
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.cluster import KMeans, DBSCAN, AgglomerativeClustering
from sklearn.metrics import silhouette_score, calinski_harabasz_score
from sklearn.decomposition import PCA
import warnings
warnings.filterwarnings('ignore')

class ProductClustering:
    def __init__(self, file_path):
        """
        Initialize the Product Clustering analysis
        """
        self.df = self.load_data(file_path)
        self.numerical_features = None
        self.scaled_data = None
        self.results = {}
        
    def load_data(self, file_path):
        """
        Load and explore the dataset
        """
        try:
            # Try different possible file formats
            df = pd.read_csv(file_path)
        except:
            try:
                df = pd.read_excel(file_path)
            except:
                print("Please ensure the file is in CSV or Excel format")
                return None
        
        print("Dataset shape:", df.shape)
        print("\nDataset info:")
        print(df.info())
        print("\nFirst few rows:")
        print(df.head())
        print("\nMissing values:")
        print(df.isnull().sum())
        
        return df
    
    def preprocess_data(self):
        """
        Preprocess the data: handle missing values, encode categorical variables, select numerical features
        """
        # Create a copy to avoid modifying original data
        df_processed = self.df.copy()
        
        # Handle missing values
        df_processed = df_processed.dropna()
        
        # Identify numerical and categorical columns
        numerical_cols = df_processed.select_dtypes(include=[np.number]).columns.tolist()
        categorical_cols = df_processed.select_dtypes(include=['object']).columns.tolist()
        
        print(f"Numerical columns: {numerical_cols}")
        print(f"Categorical columns: {categorical_cols}")
        
        # Encode categorical variables if they exist
        if categorical_cols:
            le = LabelEncoder()
            for col in categorical_cols:
                df_processed[col] = le.fit_transform(df_processed[col].astype(str))
        
        # Select numerical features for clustering
        # You might want to manually select relevant features based on your dataset
        self.numerical_features = numerical_cols
        
        # Standardize the data
        scaler = StandardScaler()
        self.scaled_data = scaler.fit_transform(df_processed[self.numerical_features])
        
        print(f"Selected {len(self.numerical_features)} numerical features for clustering")
        print(f"Scaled data shape: {self.scaled_data.shape}")
        
        return self.scaled_data
    
    def perform_kmeans(self, n_clusters=3, random_state=42):
        """
        Perform K-means clustering
        """
        print("\n" + "="*50)
        print("K-MEANS CLUSTERING")
        print("="*50)
        
        kmeans = KMeans(n_clusters=n_clusters, random_state=random_state, n_init=10)
        kmeans_labels = kmeans.fit_predict(self.scaled_data)
        
        # Calculate metrics
        silhouette_avg = silhouette_score(self.scaled_data, kmeans_labels)
        calinski_harabasz = calinski_harabasz_score(self.scaled_data, kmeans_labels)
        
        print(f"Number of clusters: {n_clusters}")
        print(f"Silhouette Score: {silhouette_avg:.4f}")
        print(f"Calinski-Harabasz Score: {calinski_harabasz:.4f}")
        print(f"Cluster sizes: {np.bincount(kmeans_labels)}")
        
        self.results['kmeans'] = {
            'labels': kmeans_labels,
            'model': kmeans,
            'silhouette': silhouette_avg,
            'calinski_harabasz': calinski_harabasz
        }
        
        return kmeans_labels
    
    def perform_dbscan(self, eps=0.5, min_samples=5):
        """
        Perform DBSCAN clustering
        """
        print("\n" + "="*50)
        print("DBSCAN CLUSTERING")
        print("="*50)
        
        dbscan = DBSCAN(eps=eps, min_samples=min_samples)
        dbscan_labels = dbscan.fit_predict(self.scaled_data)
        
        # Count clusters (excluding noise points labeled as -1)
        unique_labels = set(dbscan_labels)
        n_clusters = len(unique_labels) - (1 if -1 in unique_labels else 0)
        n_noise = list(dbscan_labels).count(-1)
        
        print(f"Number of clusters found: {n_clusters}")
        print(f"Number of noise points: {n_noise}")
        print(f"Cluster sizes: {np.bincount(dbscan_labels[dbscan_labels != -1])}")
        
        # Calculate metrics (only if there are clusters)
        if n_clusters > 0 and n_clusters < len(self.scaled_data):
            try:
                silhouette_avg = silhouette_score(self.scaled_data, dbscan_labels)
                calinski_harabasz = calinski_harabasz_score(self.scaled_data, dbscan_labels)
                print(f"Silhouette Score: {silhouette_avg:.4f}")
                print(f"Calinski-Harabasz Score: {calinski_harabasz:.4f}")
            except:
                print("Cannot calculate metrics for this clustering result")
        
        self.results['dbscan'] = {
            'labels': dbscan_labels,
            'model': dbscan,
            'n_clusters': n_clusters,
            'n_noise': n_noise
        }
        
        return dbscan_labels
    
    def perform_hierarchical(self, n_clusters=3, linkage='ward'):
        """
        Perform Agglomerative Hierarchical Clustering
        """
        print("\n" + "="*50)
        print("HIERARCHICAL CLUSTERING")
        print("="*50)
        
        hierarchical = AgglomerativeClustering(n_clusters=n_clusters, linkage=linkage)
        hierarchical_labels = hierarchical.fit_predict(self.scaled_data)
        
        # Calculate metrics
        silhouette_avg = silhouette_score(self.scaled_data, hierarchical_labels)
        calinski_harabasz = calinski_harabasz_score(self.scaled_data, hierarchical_labels)
        
        print(f"Number of clusters: {n_clusters}")
        print(f"Linkage method: {linkage}")
        print(f"Silhouette Score: {silhouette_avg:.4f}")
        print(f"Calinski-Harabasz Score: {calinski_harabasz:.4f}")
        print(f"Cluster sizes: {np.bincount(hierarchical_labels)}")
        
        self.results['hierarchical'] = {
            'labels': hierarchical_labels,
            'model': hierarchical,
            'silhouette': silhouette_avg,
            'calinski_harabasz': calinski_harabasz
        }
        
        return hierarchical_labels
    
    def find_optimal_k(self, max_k=10):
        """
        Find optimal number of clusters for K-means using elbow method and silhouette score
        """
        print("\n" + "="*50)
        print("FINDING OPTIMAL NUMBER OF CLUSTERS")
        print("="*50)
        
        inertias = []
        silhouette_scores = []
        
        k_range = range(2, max_k + 1)
        
        for k in k_range:
            kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
            kmeans.fit(self.scaled_data)
            inertias.append(kmeans.inertia_)
            
            labels = kmeans.labels_
            if len(set(labels)) > 1:  # More than one cluster
                silhouette_scores.append(silhouette_score(self.scaled_data, labels))
            else:
                silhouette_scores.append(0)
        
        # Plot results
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 5))
        
        # Elbow curve
        ax1.plot(k_range, inertias, 'bo-')
        ax1.set_xlabel('Number of Clusters')
        ax1.set_ylabel('Inertia')
        ax1.set_title('Elbow Method')
        ax1.grid(True)
        
        # Silhouette scores
        ax2.plot(k_range, silhouette_scores, 'ro-')
        ax2.set_xlabel('Number of Clusters')
        ax2.set_ylabel('Silhouette Score')
        ax2.set_title('Silhouette Score Method')
        ax2.grid(True)
        
        plt.tight_layout()
        plt.show()
        
        # Find optimal k based on silhouette score
        optimal_k = k_range[np.argmax(silhouette_scores)]
        print(f"Recommended number of clusters: {optimal_k}")
        
        return optimal_k
    
    def visualize_clusters(self, method='kmeans'):
        """
        Visualize clustering results using PCA for dimensionality reduction
        """
        if method not in self.results:
            print(f"No results available for {method}")
            return
        
        # Reduce to 2D using PCA for visualization
        pca = PCA(n_components=2)
        reduced_data = pca.fit_transform(self.scaled_data)
        
        labels = self.results[method]['labels']
        
        plt.figure(figsize=(10, 8))
        scatter = plt.scatter(reduced_data[:, 0], reduced_data[:, 1], 
                             c=labels, cmap='viridis', alpha=0.7)
        plt.colorbar(scatter)
        plt.title(f'{method.upper()} Clustering Results (PCA-reduced)')
        plt.xlabel('Principal Component 1')
        plt.ylabel('Principal Component 2')
        
        # Add cluster centers for K-means
        if method == 'kmeans':
            centers_2d = pca.transform(self.results[method]['model'].cluster_centers_)
            plt.scatter(centers_2d[:, 0], centers_2d[:, 1], 
                       c='red', marker='x', s=200, linewidths=3)
        
        plt.grid(True, alpha=0.3)
        plt.show()
        
        print(f"PCA explained variance ratio: {pca.explained_variance_ratio_}")
        print(f"Total explained variance: {sum(pca.explained_variance_ratio_):.4f}")
    
    def compare_clustering_methods(self):
        """
        Compare the performance of different clustering methods
        """
        print("\n" + "="*50)
        print("CLUSTERING METHODS COMPARISON")
        print("="*50)
        
        comparison_data = []
        
        for method, result in self.results.items():
            if method == 'dbscan':
                comparison_data.append({
                    'Method': method.upper(),
                    'Clusters': result['n_clusters'],
                    'Noise Points': result['n_noise'],
                    'Silhouette Score': 'N/A' if 'silhouette' not in result else f"{result['silhouette']:.4f}"
                })
            else:
                comparison_data.append({
                    'Method': method.upper(),
                    'Clusters': len(np.unique(result['labels'])),
                    'Noise Points': 'N/A',
                    'Silhouette Score': f"{result['silhouette']:.4f}"
                })
        
        comparison_df = pd.DataFrame(comparison_data)
        print(comparison_df)
        
        return comparison_df
    
    def analyze_cluster_characteristics(self, method='kmeans'):
        """
        Analyze the characteristics of each cluster
        """
        if method not in self.results:
            print(f"No results available for {method}")
            return
        
        labels = self.results[method]['labels']
        
        # Add cluster labels to original data
        df_with_clusters = self.df.copy()
        df_with_clusters['Cluster'] = labels
        
        # Calculate mean values for each cluster
        if self.numerical_features:
            cluster_means = df_with_clusters.groupby('Cluster')[self.numerical_features].mean()
            
            print(f"\nCluster Characteristics for {method.upper()}:")
            print("="*50)
            print(cluster_means)
            
            # Plot cluster characteristics
            plt.figure(figsize=(12, 8))
            cluster_means.T.plot(kind='bar', figsize=(12, 8))
            plt.title(f'Cluster Characteristics - {method.upper()}')
            plt.xlabel('Features')
            plt.ylabel('Mean Value')
            plt.legend(title='Cluster')
            plt.xticks(rotation=45)
            plt.tight_layout()
            plt.show()
        
        return df_with_clusters

def main():
    """
    Main function to run the product clustering analysis
    """
    # Initialize the clustering analysis
    # Replace 'path_to_your_file.csv' with the actual path to your dataset
    file_path = 'path_to_your_file.csv'  # Update this path
    
    product_clustering = ProductClustering(file_path)
    
    if product_clustering.df is None:
        print("Failed to load dataset. Please check the file path.")
        return
    
    # Preprocess the data
    product_clustering.preprocess_data()
    
    # Find optimal number of clusters for K-means
    optimal_k = product_clustering.find_optimal_k(max_k=8)
    
    # Perform clustering with different methods
    print("\nPerforming clustering with different methods...")
    
    # K-means with optimal k
    kmeans_labels = product_clustering.perform_kmeans(n_clusters=optimal_k)
    
    # DBSCAN (you might need to tune eps and min_samples)
    dbscan_labels = product_clustering.perform_dbscan(eps=0.5, min_samples=5)
    
    # Hierarchical clustering
    hierarchical_labels = product_clustering.perform_hierarchical(n_clusters=optimal_k)
    
    # Compare methods
    comparison_df = product_clustering.compare_clustering_methods()
    
    # Visualize results
    print("\nVisualizing clustering results...")
    product_clustering.visualize_clusters('kmeans')
    product_clustering.visualize_clusters('dbscan')
    product_clustering.visualize_clusters('hierarchical')
    
    # Analyze cluster characteristics
    print("\nAnalyzing cluster characteristics...")
    kmeans_clusters_df = product_clustering.analyze_cluster_characteristics('kmeans')
    hierarchical_clusters_df = product_clustering.analyze_cluster_characteristics('hierarchical')
    
    # Save results if needed
    kmeans_clusters_df.to_csv('kmeans_clustering_results.csv', index=False)
    hierarchical_clusters_df.to_csv('hierarchical_clustering_results.csv', index=False)
    
    print("\nAnalysis completed successfully!")
    print("Results have been saved to CSV files.")

if __name__ == "__main__":
    main()