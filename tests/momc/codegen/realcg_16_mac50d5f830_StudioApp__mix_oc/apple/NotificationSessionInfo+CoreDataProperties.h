//
//  NotificationSessionInfo+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import ".NotificationSessionInfo+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface NotificationSessionInfo (CoreDataProperties)

+ (NSFetchRequest<NotificationSessionInfo *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, copy) NSString *customerID;
@property (nullable, nonatomic, copy) NSString *deviceID;
@property (nullable, nonatomic, copy) NSString *identifier;
@property (nonatomic) BOOL originatedHere;

@end

NS_ASSUME_NONNULL_END
