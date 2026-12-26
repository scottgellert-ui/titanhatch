import numpy as np,fast_simplification as fs,trimesh,xatlas,sys
v=np.fromfile('m.v',np.float32).reshape(-1,3);f=np.fromfile('m.f',np.int32).reshape(-1,3);f=f[(f>=0).all(1)]
print(v.shape,f.shape,v.min(0),v.max(0))
m=trimesh.Trimesh(v,f,process=True)
c=m.split(only_watertight=False);print('pieces',len(c));m=max(c,key=lambda x:len(x.faces))
T=int(sys.argv[1]);v2,f2=fs.simplify(m.vertices.astype(np.float32),m.faces.astype(np.int32),target_reduction=1-T/len(m.faces),agg=3)
m=trimesh.Trimesh(v2,f2,process=True);m.update_faces(m.nondegenerate_faces());m.remove_unreferenced_vertices();trimesh.repair.fix_normals(m);print('low',len(m.vertices),len(m.faces),'vol',m.volume)
co=xatlas.ChartOptions();co.max_cost=4.;co.normal_deviation_weight=1.4;po=xatlas.PackOptions();po.resolution=2048;po.padding=4;po.bilinear=True
A=xatlas.Atlas();n=np.array(m.vertex_normals,np.float32);A.add_mesh(np.array(m.vertices,np.float32),np.array(m.faces,np.uint32),n);A.generate(co,po);vm,ix,uv=A[0]
print('uv verts',len(vm),'util',A.utilization,'charts',A.chart_count,A.width,A.height)
np.savez('low.npz',p=np.array(m.vertices,np.float32)[vm],n=n[vm],uv=uv.astype(np.float32),f=ix.astype(np.uint32))
