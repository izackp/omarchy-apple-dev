//
//  Studio+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import ".Studio+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface Studio (CoreDataProperties)

+ (NSFetchRequest<Studio *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, copy) NSString *email;
@property (nullable, nonatomic, copy) NSString *identifier;
@property (nullable, nonatomic, copy) NSString *logoUrl;
@property (nullable, nonatomic, copy) NSString *name;
@property (nullable, nonatomic, copy) NSString *phone;
@property (nullable, nonatomic, retain) User *user;

@end

NS_ASSUME_NONNULL_END
