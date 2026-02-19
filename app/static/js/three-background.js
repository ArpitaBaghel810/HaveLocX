// Three.js Professional Background - Clean & Formal
const container = document.getElementById('canvas-container');

const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(75, window.innerWidth / window.innerHeight, 0.1, 1000);
const renderer = new THREE.WebGLRenderer({ alpha: true, antialias: true });

renderer.setSize(window.innerWidth, window.innerHeight);
renderer.setClearColor(0x000000, 0); // Transparent background
renderer.setPixelRatio(window.devicePixelRatio);
container.appendChild(renderer.domElement);

// Create a more subtle, professional background
const geometry = new THREE.BufferGeometry();

// Fewer particles for a cleaner look
const particlesCount = 800;
const posArray = new Float32Array(particlesCount * 3);

// Create particles in a more organized pattern
for(let i = 0; i < particlesCount * 3; i += 3) {
    // Create a gentle sphere distribution instead of random cube
    const radius = 8;
    const theta = Math.random() * Math.PI * 2;
    const phi = Math.acos((Math.random() * 2) - 1);
    
    // Sphere distribution for more elegant look
    posArray[i] = Math.sin(phi) * Math.cos(theta) * radius;
    posArray[i+1] = Math.sin(phi) * Math.sin(theta) * radius;
    posArray[i+2] = Math.cos(phi) * radius;
    
    // Add some variation to make it less perfect
    if (i % 3 === 0) {
        posArray[i] += (Math.random() - 0.5) * 2;
        posArray[i+1] += (Math.random() - 0.5) * 2;
        posArray[i+2] += (Math.random() - 0.5) * 2;
    }
}

particlesGeometry.setAttribute('position', new THREE.BufferAttribute(posArray, 3));

// Create material with subtle colors - professional blue/gray theme
const particlesMaterial = new THREE.PointsMaterial({
    size: 0.03,
    color: 0x4a90e2, // Professional blue
    transparent: true,
    opacity: 0.4,
    blending: THREE.NormalBlending, // More subtle than AdditiveBlending
    sizeAttenuation: true
});

// Create mesh
const particlesMesh = new THREE.Points(particlesGeometry, particlesMaterial);
scene.add(particlesMesh);

// Add a second layer of even smaller particles for depth
const geometry2 = new THREE.BufferGeometry();
const posArray2 = new Float32Array(400 * 3);

for(let i = 0; i < 400 * 3; i += 3) {
    posArray2[i] = (Math.random() - 0.5) * 20;
    posArray2[i+1] = (Math.random() - 0.5) * 20;
    posArray2[i+2] = (Math.random() - 0.5) * 20;
}

geometry2.setAttribute('position', new THREE.BufferAttribute(posArray2, 3));

const particlesMaterial2 = new THREE.PointsMaterial({
    size: 0.02,
    color: 0x2c3e50, // Dark blue-gray
    transparent: true,
    opacity: 0.2,
    blending: THREE.NormalBlending,
    sizeAttenuation: true
});

const particlesMesh2 = new THREE.Points(geometry2, particlesMaterial2);
scene.add(particlesMesh2);

// Camera position
camera.position.z = 10;

// Mouse interaction - more subtle
let mouseX = 0;
let mouseY = 0;

document.addEventListener('mousemove', (event) => {
    mouseX = (event.clientX / window.innerWidth) * 2 - 1;
    mouseY = -(event.clientY / window.innerHeight) * 2 + 1;
});

// Animation - much slower and more elegant
const animate = () => {
    requestAnimationFrame(animate);
    
    // Very slow rotation for a professional feel
    particlesMesh.rotation.y += 0.0002;
    particlesMesh.rotation.x += 0.0001;
    particlesMesh2.rotation.y -= 0.00015;
    particlesMesh2.rotation.x -= 0.0001;
    
    // Subtle parallax effect
    particlesMesh.rotation.y += mouseX * 0.0002;
    particlesMesh.rotation.x += mouseY * 0.0002;
    particlesMesh2.rotation.y += mouseX * 0.0001;
    particlesMesh2.rotation.x += mouseY * 0.0001;
    
    renderer.render(scene, camera);
};

animate();

// Handle window resize
window.addEventListener('resize', () => {
    camera.aspect = window.innerWidth / window.innerHeight;
    camera.updateProjectionMatrix();
    renderer.setSize(window.innerWidth, window.innerHeight);
});

// Set container style - solid gradient background as base
container.style.position = 'fixed';
container.style.top = '0';
container.style.left = '0';
container.style.width = '100%';
container.style.height = '100%';
container.style.zIndex = '-1';
container.style.background = 'linear-gradient(145deg, #f5f7fa 0%, #e9eef2 100%)'; // Light professional gradient
