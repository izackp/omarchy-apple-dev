//
//  AccessToken+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "AccessToken+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface AccessToken (CoreDataProperties)

+ (NSFetchRequest<AccessToken *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, copy) NSString *refreshToken;
@property (nullable, nonatomic, copy) NSString *token;

@end

NS_ASSUME_NONNULL_END
