import trimesh

def get_centroid_from_stl(file_path):
    # Load the STL file using trimesh
    mesh = trimesh.load(file_path)
    #mesh.apply_translation(-mesh.bounds.mean(axis=0))  # Center the mesh at the origin

    # Calculate the centroid of the mesh
    centroidMass = mesh.center_mass
    centroidGeometric = mesh.centroid
    centroidBox = mesh.bounds.mean(axis=0)

    return centroidMass, centroidGeometric, centroidBox

# Example usage
if __name__ == "__main__":
    stl_file = r"D:\VisualStudio\Proyects\RoboticLab\modelsSTL\Car engine.stl"
    centroidMass, centroidGeometric, centroidBox = get_centroid_from_stl(stl_file)
    print(f"Centroid (Mass): {centroidMass}")
    print(f"Centroid (Geometric): {centroidGeometric}")
    print(f"Centroid (Bounding Box): {centroidBox}")