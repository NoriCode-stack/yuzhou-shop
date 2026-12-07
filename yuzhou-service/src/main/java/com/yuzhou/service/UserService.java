package com.yuzhou.service;

import com.yuzhou.domain.entity.User;
import com.yuzhou.service.dto.LoginDTO;
import com.yuzhou.service.dto.RegisterDTO;

import java.util.Map;

public interface UserService {

    Map<String, Object> login(LoginDTO dto);

    Map<String, Object> register(RegisterDTO dto);

    User getById(Long id);
}
