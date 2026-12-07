package com.yuzhou.web.config;

import io.swagger.v3.oas.models.OpenAPI;
import io.swagger.v3.oas.models.info.Contact;
import io.swagger.v3.oas.models.info.Info;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

@Configuration
public class OpenApiConfig {

    @Bean
    public OpenAPI yuzhouOpenAPI() {
        return new OpenAPI().info(new Info()
                .title("钧都优品·禹州特色产品交易平台 API")
                .description("Spring Boot + MyBatis-Plus 后端接口文档")
                .version("v1.0")
                .contact(new Contact().name("课程设计·单人项目")));
    }
}
