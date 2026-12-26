import service from "@/utils/axios/sd/request";
import fetchService from "@/utils/fetch/index";
//文字Generar imagen
export const txt2img = async (data) => {
  return await service({
    url: "/sdapi/v1/txt2img",
    method: "post",
    data,
  });
};
//进度条
export const progress = async (data) => {
  return await service({
    url: "/sdapi/v1/progress",
    method: "get",
    data,
  });
};
//Detener生图
export const interrupt = async (data) => {
  return await service({
    url: "/sdapi/v1/interrupt",
    method: "post",
    data,
  });
};
//轮询
export const interrogate = async (data) => {
  return await service({
    url: "/sdapi/v1/interrogate",
    method: "post",
    data,
  });
};
//当前电脑配置详情
export const sysinfoDownload = async (data) => {
  return await service({
    url: "/internal/sysinfo-download",
    method: "get",
    data,
  });
};
//获得小Modelo
export const getLoras = async (data) => {
  return await service({
    url: "/sdapi/v1/loras",
    method: "get",
    data,
  });
};
//刷新小Modelo
export const refreshLoras = async (data) => {
  return await service({
    url: "/sdapi/v1/refresh-loras",
    method: "get",
    data,
  });
};
//cs
export const lobeConfig = async (data) => {
  return await service({
    url: "/lobe/config",
    method: "get",
    data,
  });
};
//获得大Modelo
export const sdModels = async (data) => {
  return await service({
    url: "/sdapi/v1/sd-models",
    method: "get",
    data,
  });
};
//刷新大Modelo
export const refreshSdModels = async (data) => {
  return await service({
    url: "/sdapi/v1/refresh-checkpoints",
    method: "post",
    data,
  });
};
//获得配置
export const sdOptions = async (data) => {
  return await service({
    url: "/sdapi/v1/options",
    method: "get",
    data,
  });
};

// 获得 大Modelo Vaes
// export const sdVae = async (data) => {
//   return await service({
//     url: "/sdapi/v1/sd-vae",
//     method: "get",
//     data,
//   });
// }

//文字Generar imagen fetch
// export const txt2imgFetch = (data) => {
//   fetchService('/sdapi/v1/txt2img',{
//     method: "post",
//     responseType: 'stream',
//     headers: {
//       "Content-Type": "application/json",
//     },
//     body:JSON.stringify({data}),
//   });
// }
