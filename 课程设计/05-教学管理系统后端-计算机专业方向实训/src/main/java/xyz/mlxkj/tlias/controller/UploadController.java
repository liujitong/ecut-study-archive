package xyz.mlxkj.tlias.controller;

import xyz.mlxkj.tlias.pojo.Result;
import xyz.mlxkj.tlias.utils.AliyunOSSOperator;
import lombok.extern.slf4j.Slf4j;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RestController;
import org.springframework.web.multipart.MultipartFile;
import java.io.File;
import java.util.UUID;


@RestController
public class UploadController {
    
    private Logger log = LoggerFactory.getLogger(UploadController.class);
  
    @Autowired
    private AliyunOSSOperator aliyunOSSOperator;

    /**
     * 上传文件 - 参数名file
     */
    @PostMapping("/upload")
    public Result upload(MultipartFile file) throws Exception {
        log.info("上传文件： {}", file);
        if (!file.isEmpty()) {
            // 生成唯一文件名
            String originalFilename = file.getOriginalFilename();
            String extName = originalFilename.substring(originalFilename.lastIndexOf("."));
            String uniqueFileName = UUID.randomUUID().toString().replace("-", "") + extName;
            // 上传文件
            String url = aliyunOSSOperator.upload(file.getBytes(), uniqueFileName);
//            log输出对url
            log.info("上传成功，文件地址：{}", url);
            return Result.success(url);
        }
        return Result.error("上传失败");
    }
}