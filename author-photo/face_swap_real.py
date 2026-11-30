"""Put the REAL face (donor photo) onto a generated pose image (base).
Aligns on eyes/nose/mouth corners, blends with a feathered face mask and a mild
lightness match so the seam disappears. Usage: BASE DONOR OUT MODEL"""
import sys, numpy as np, cv2, mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions
base_p, donor_p, out_p, model = sys.argv[1:5]
det = vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(base_options=BaseOptions(model_asset_path=model), num_faces=1))
def lm(img):
    r = det.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(img, cv2.COLOR_BGR2RGB)))
    h, w = img.shape[:2]; return np.array([[p.x*w, p.y*h] for p in r.face_landmarks[0]], np.float32)
B = cv2.imread(base_p); D = cv2.imread(donor_p)
lb, ld = lm(B), lm(D)
idx = [33,133,362,263,168,6,1,61,291,10,152]
M,_ = cv2.estimateAffinePartial2D(ld[idx], lb[idx])
W = cv2.warpAffine(D, M, (B.shape[1], B.shape[0]), flags=cv2.INTER_LANCZOS4)
ldw = (np.c_[ld, np.ones(len(ld))] @ M.T).astype(np.float32)
oval = [10,338,297,332,284,251,389,356,454,323,361,288,397,365,379,378,400,377,152,148,176,149,150,136,172,58,132,93,234,127,162,21,54,103,67,109]
mask = np.zeros(B.shape[:2], np.uint8)
cv2.fillPoly(mask, [cv2.convexHull(ldw[oval].astype(np.int32))], 255)
fh = np.linalg.norm(lb[10]-lb[152])
mask = cv2.erode(mask, np.ones((int(fh*0.04)|1,)*2, np.uint8))
k = int(fh*0.07)|1
mask = cv2.GaussianBlur(mask, (k*2+1,k*2+1), 0)
# mild lightness/colour match of donor face to base face (40%) so lighting agrees
m = mask>128
Wl = cv2.cvtColor(W, cv2.COLOR_BGR2LAB).astype(np.float32); Bl = cv2.cvtColor(B, cv2.COLOR_BGR2LAB).astype(np.float32)
for c in range(3): Wl[...,c] += (Bl[...,c][m].mean()-Wl[...,c][m].mean())*0.4
W = cv2.cvtColor(np.clip(Wl,0,255).astype(np.uint8), cv2.COLOR_LAB2BGR)
a = mask[...,None]/255.0
out = (W*a + B*(1-a)).astype(np.uint8)
cv2.imwrite(out_p, out, [cv2.IMWRITE_JPEG_QUALITY, 95]); print('ok fh', fh)
