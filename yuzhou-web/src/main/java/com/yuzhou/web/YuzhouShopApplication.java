package com.yuzhou.web;

import org.mybatis.spring.annotation.MapperScan;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;

@SpringBootApplication(scanBasePackages = "com.yuzhou")
@MapperScan("com.yuzhou.domain.mapper")
public class YuzhouShopApplication {

    public static void main(String[] args) {
        SpringApplication.run(YuzhouShopApplication.class, args);
    }
}
