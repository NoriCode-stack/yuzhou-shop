package com.yuzhou.service.impl;

import com.baomidou.mybatisplus.core.toolkit.Wrappers;
import com.yuzhou.common.exception.BizException;
import com.yuzhou.common.util.JwtUtil;
import com.yuzhou.domain.entity.User;
import com.yuzhou.domain.mapper.UserMapper;
import com.yuzhou.service.UserService;
import com.yuzhou.service.dto.LoginDTO;
import com.yuzhou.service.dto.RegisterDTO;
import lombok.RequiredArgsConstructor;
import org.springframework.stereotype.Service;
import org.springframework.util.DigestUtils;
import org.springframework.util.StringUtils;

import java.nio.charset.StandardCharsets;
import java.util.HashMap;
import java.util.Map;

@Service
@RequiredArgsConstructor
public class UserServiceImpl implements UserService {

    private final UserMapper userMapper;

    @Override
    public Map<String, Object> login(LoginDTO dto) {
        User user = userMapper.selectOne(Wrappers.<User>lambdaQuery()
                .eq(User::getUsername, dto.getUsername()));
        if (user == null) {
            throw new BizException("账号不存在");
        }
        String md5 = DigestUtils.md5DigestAsHex(dto.getPassword().getBytes(StandardCharsets.UTF_8));
        if (!md5.equals(user.getPassword())) {
            throw new BizException("密码错误");
        }
        if (user.getStatus() != null && user.getStatus() == 0) {
            throw new BizException("账号已被禁用");
        }
        user.setPassword(null);
        Map<String, Object> result = new HashMap<>();
        result.put("token", JwtUtil.createToken(user.getId(), user.getUsername(), user.getRole()));
        result.put("user", user);
        return result;
    }

    @Override
    public Map<String, Object> register(RegisterDTO dto) {
        Long count = userMapper.selectCount(Wrappers.<User>lambdaQuery()
                .eq(User::getUsername, dto.getUsername()));
        if (count != null && count > 0) {
            throw new BizException("账号已存在，请更换");
        }
        User user = new User();
        user.setUsername(dto.getUsername());
        user.setPassword(DigestUtils.md5DigestAsHex(dto.getPassword().getBytes(StandardCharsets.UTF_8)));
        user.setNickname(StringUtils.hasText(dto.getNickname()) ? dto.getNickname() : dto.getUsername());
        user.setPhone(dto.getPhone());
        user.setRole("USER");
        user.setStatus(1);
        userMapper.insert(user);

        user.setPassword(null);
        Map<String, Object> result = new HashMap<>();
        result.put("token", JwtUtil.createToken(user.getId(), user.getUsername(), user.getRole()));
        result.put("user", user);
        return result;
    }

    @Override
    public User getById(Long id) {
        User user = userMapper.selectById(id);
        if (user == null) {
            throw new BizException("用户不存在");
        }
        user.setPassword(null);
        return user;
    }
}
